import pygame
from properties import *
import traceback
from color_pick import *
from font_name import *
import time
import cv2
from keras.models import load_model
import numpy as np
import csv
import gspread
from datetime import datetime
import os



class config:
    def __init__(self, w=None, h=None):
        pygame.init()

        if w and h:
            self.screen_w = w
            self.screen_h = h
        else:
            self.screen_w = pygame.display.Info().current_w
            self.screen_h = pygame.display.Info().current_h
        self.scale_x = self.screen_w / 100
        self.scale_y = self.screen_h / 100

        self.display = pygame.display.set_mode((self.screen_w,
                                                self.screen_h))
        self.display.fill(tuple(color("gray")))
        pygame.display.set_caption("garbage classification")

        self.counting = 0

        self.plastic = 0
        self.glass = 0
        self.can = 0

    def background(self, img_path):
        img = pygame.image.load(img_path)
        img = pygame.transform.scale(img, (self.screen_w,
                                           self.screen_h))
        img_rect = img.get_rect()
        img_rect.topleft = (0, 0)
        self.display.blit(img, img_rect)

    def msg(self, message, color, family, size, x, y, align="center"):
        x = x * self.scale_x
        y = y * self.scale_y
        size = int(size * (self.screen_w/1920))

        font = pygame.font.Font(family, size)
        text = font.render(message, True, tuple(color))
        text_rect = text.get_rect()

        if align == "center":
            text_rect.center = (x, y)
        elif align == "topleft":
            text_rect.topleft = (x, y)
        elif align == "topright":
            text_rect.topright = (x, y)

        self.display.blit(text, text_rect)

    def rectangle(self, color, x, y, w, h, border_radius=0, align="center"):
        if align == "center":
            x = (x - (w/2)) / self.scale_x
            y = (y - (h/2)) / self.scale_y
        elif align == "topleft":
            x = x * self.scale_x
            y = y * self.scale_y
        elif align == "topright":
            x = (x - w) * self.scale_x
            y = (y - (h/2)) * self.scale_y

        w = int(w * self.scale_x)
        h = int(h * self.scale_y)
        
        rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(self.display, tuple(color), rect, border_radius)

    def cap_run(self):
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        self.init_model()

        return cap

    def capture(self, cap, x, y, w, h, align="center"):
        x = x * self.scale_x
        y = y * self.scale_y
        w = int(w * self.scale_x)
        h = int(h * self.scale_y)
        
        ret, self.img = cap.read()
        self.img = cv2.flip(self.img, 1)

        if (self.counting % 120) == 0:
            self.predict(self.img)

        pycam = pygame.image.frombuffer(self.img.tobytes(), self.img.shape[1::-1], "BGR")
        pycam = pygame.transform.scale(pycam, (w, h))
        pycam_rect = pycam.get_rect()

        if align == "center":
            pycam_rect.center = (x, y)
        if align == "topleft":
            pycam_rect.topleft = (x, y)
        if align == "topright":
            pycam_rect.topright = (x, y)

        self.display.blit(pycam, pycam_rect)

        self.counting += 1

        return self.plastic, self.glass, self.can

    def init_model(self):
        self.model = load_model("keras_model.h5", compile=False)
        self.class_names = open("labels.txt", "r").readlines()
        
    def predict(self, img):
        image = cv2.resize(self.img, (224, 224), interpolation=cv2.INTER_AREA)
        image = np.asarray(image, dtype=np.float32).reshape(1, 224, 224, 3)
        image = (image / 127.5) - 1

        prediction = self.model.predict(image)
        index = np.argmax(prediction)
        class_name = self.class_names[index][2:-1]
        class_name.replace("\n", "")
        confidence_score = round((prediction[0][index])*100)  
        if confidence_score > 98:
            print("True")
            if class_name == "Plastic bottle":
                self.plastic += 1
                print(f" plastic {self.plastic}")
            if class_name == "Glass bottle":
                self.glass += 1
                print(f" glass {self.glass}")
            if class_name == "Metal can":
                self.can += 1
                print(f" can {self.can}")
                
        print("Class:", class_name, end="\n")
        print("Confidence Score:", confidence_score, "%")

    def spread_sheet(self, user_id, plastic, glass, can, result):
        gc = gspread.service_account(filename=os.environ.get("GSHEET_CREDENTIALS", "credentials.json"))
        sh = gc.open_by_key(os.environ["GSHEET_KEY"])
        worksheet = sh.get_worksheet(0)

        counting = 1
        running = True
        while running:
            value_list = worksheet.col_values(1)
            value_list.remove("user_id")
            print(value_list)
            if user_id in value_list:
                print("found user_id...")
                cell = worksheet.find(user_id)
                
                plastic_val = worksheet.cell(cell.row, 5).value
                glass_val = worksheet.cell(cell.row, 6).value
                can_val = worksheet.cell(cell.row, 7).value
                points_val = worksheet.cell(cell.row, 8).value

                if plastic_val != None:
                    plastic_val = int(plastic_val) + plastic
                    glass_val = int(glass_val) + glass
                    can_val = int(can_val) + can
                    points_val = int(points_val) + result
                    print(f"plastic : {plastic_val}")
                    print(f"glass : {glass_val}")
                    print(f"can : {can_val}")
                    print(f"result : {points_val}")
                    worksheet.update_cell(cell.row, 5, str(plastic_val))
                    worksheet.update_cell(cell.row, 6, str(glass_val))
                    worksheet.update_cell(cell.row, 7, str(can_val))
                    worksheet.update_cell(cell.row, 8, str(points_val))
                else:
                    print(f"plastic : {plastic}")
                    print(f"glass : {glass}")
                    print(f"can : {can}")
                    print(f"result : {result}")
                    worksheet.update_cell(cell.row, 5, str(plastic))
                    worksheet.update_cell(cell.row, 6, str(glass))
                    worksheet.update_cell(cell.row, 7, str(can))
                    worksheet.update_cell(cell.row, 8, str(result))

                print("updating done...")

                self.plastic = 0
                self.glass = 0
                self.can = 0

                self.timestamp(sh, user_id, plastic, glass, can, result)

                running = False
            else:
                check_none = worksheet.cell(counting, 1).value
                if check_none == None:
                    print("this row [{counting}] is ready to use")
                    worksheet.update_cell(counting, 1, str(user_id))
                else:
                    print(f"row [{counting}] is not empty")
                    counting += 1

    def timestamp(self, sh, user_id, plastic, glass, can, result):
        worksheet = sh.get_worksheet(1)

        user_counting = int(worksheet.cell(2, 8).value)
        counting = 2
        running = True
        while running:
            check_none = worksheet.cell(counting, 1).value
            if check_none == None:
                print(f"row [{counting}] is empty")
                dt = datetime.now()
                worksheet.update_cell(counting, 1, str(dt))
                worksheet.update_cell(counting, 2, str(user_id))
                worksheet.update_cell(counting, 3, str(plastic))
                worksheet.update_cell(counting, 4, str(glass))
                worksheet.update_cell(counting, 5, str(can))
                worksheet.update_cell(counting, 6, str(result))

                worksheet.update_cell(2, 8, str(counting))

                running = False
            else:
                print(f"row [{counting}] is not-empty")
                counting += 1

        
            
        

        
        
        
        
