import pygame
from color_pick import *
from properties import *
from font_name import *
from config import config
import cv2
import traceback
import time
from keras.models import load_model
import numpy as np
import gspread

class garbage:
    def __init__(self, w=None, h=None):
        # define class of configuration
        self.conf = config(w, h)

        # define amount
        self.plastic = 0
        self.glass = 0
        self.can = 0

        # define rating
        self.p_rate = 2
        self.g_rate = 10
        self.c_rate = 12
        
        # initial screen
        self.screen_a()
        self.page = 1
        print(f"currently in page [{self.page}]")

        # timer for display countdown
        self.countdown = 10

        # textbox of screen_b()
        self.textbox = ""

        # define result pointing
        self.result = 0
        

    def screen_a(self):
        bg_1 = r"pic/bg-1.jpg"
        self.conf.background(bg_1)

        # title message
        title = ("GARBAGE", "CLASSIFICATION","VERSION 1.0")
        self.conf.msg(title[0], color("green"), glacial_bold, 120, 95, 10, "topright")
        self.conf.msg(title[1], color("black"), glacial_bold, 120, 95, 25, "topright")
        self.conf.msg(title[2], color("black"), glacial_regular, 49, 95, 40, "topright")

        # button message
        btn_msg = "เริ่มต้น กด (enter)"
        self.conf.msg(btn_msg, color("black"), cloudsoft_bold, 79.1, 69, 70, "center")
        
    def screen_b(self):
        bg_2 = r"pic/bg-2.jpg"
        self.conf.background(bg_2)

        # heading message
        heading = ("ขอต้อนรับสู่ Garbage Classification",
                   "กรุณากรอกรหัสนักศึกษาด้านล่างเพื่อสะสมคะเเนนของคุณ",
                   "(หากยังไม่สมัครสมาชิก กรุณาสมัครสมาชิกก่อนได้ที่ smart bin linebot)")
        self.conf.msg(heading[0], color("black"), cloudsoft_bold, 61.9, 50, 10)
        self.conf.msg(heading[1], color("black"), cloudsoft_light, 63.2, 50, 17)
        self.conf.msg(heading[2], color("black"), cloudsoft_light, 34.7, 50, 24)

        # numpad message
        number = (1, 2, 3, 4, 5, 6, 7, 8, 9, 0)
        count = 0
        for col in (48, 63, 78, 93):
            for row in (39, 50, 61):
                if (not (col, row) == (93, 39)) and (not (col, row) == (93, 61)):
                    self.conf.msg(str(number[count]), color("black"), cloudsoft_bold,
                              61.9, row, col)
                    count += 1

        self.conf.msg(self.textbox, color("black"), cloudsoft_bold, 60, 50, 34, "center")
        
    def screen_c(self):
        bg_3 = r"pic/bg-3.jpg"
        self.conf.background(bg_3)

        # heading message
        heading = ("รายการทิ้งขยะ", "รวมคะแนน", "อัตราการแลกคะแนน")
        self.conf.msg(heading[0], color("black"), cloudsoft_bold, 59.5, 22.7, 9.18)
        self.conf.msg(heading[0], color("black"), cloudsoft_bold, 59.5, 21.9, 56.3)
        self.conf.msg(heading[0], color("black"), cloudsoft_bold, 57, 72.7, 55.3)

        # content message
        f_class = ("ขวดพลาสติก", "ขวดแก้ว", "กระป๋องอะลูมิเนียม")
        l_class = ("ชิ้น", "คะแนน", "คะแนน/ชิ้น")
        amount = (self.plastic, self.glass, self.can)
        rating = (self.p_rate, self.g_rate, self.c_rate)
        pointing = ((self.plastic * self.p_rate),
                  (self.glass * self.g_rate),
                  (self.can * self.c_rate))
        self.result = sum(pointing)

        # counting content
        for index, key in enumerate((20.5, 31, 40.5)):
            self.conf.msg(f_class[index], color("black"), cloudsoft_bold,
                          44.6, 6.6, key, "topleft")
            self.conf.msg(l_class[0], color("black"), cloudsoft_bold,
                          44.6, 37.8, key, "topright")
            self.conf.msg(str(amount[index]), color("black"), cloudsoft_bold,
                          44.6, 27.8, (key + 2.8))
        # pointing content
        self.conf.msg(l_class[1], color("black"), cloudsoft_bold, 59.5, 21.9, 90)
        self.conf.msg(str(self.result), color("black"), cloudsoft_bold, 100, 21.9, 78)

        # rating content
        for index, key in enumerate((65, 70.4, 75.8)):
            self.conf.msg(f_class[index], color("black"), cloudsoft_bold,
                          40.9, 54, key, "topleft")
            self.conf.msg(l_class[2], color("black"), cloudsoft_bold,
                          40.9, 92, key, "topright")
            self.conf.msg(str(rating[index]), color("black"), cloudsoft_bold,
                          40.9, 76, (key + 2.8))
            
        # button message
        button = ("ยืนยัน (ENTER)", "ออก (0)")
        self.conf.msg(button[0], color("black"), cloudsoft_bold, 45, 63, 91.1)
        self.conf.msg(button[1], color("black"), cloudsoft_bold, 45, 81.3, 91.1)

        # opencv part
        plastic, glass, can = self.conf.capture(self.cap, 75, 25, 40, 40)
        self.plastic = plastic
        self.glass = glass
        self.can = can
        
    def screen_d(self):
        bg_4 = r"pic/bg-4.jpg"
        self.conf.background(bg_4)

        # heading message
        heading = "สรุปรายการทั้งหมด"
        self.conf.msg(heading, color("black"), cloudsoft_bold, 59.5, 50, 10)

        # title message
        title = ("รายการ", "จำนวน", "X", "แต้ม", "รวม")
        for index, key in enumerate((12, 42, 62, 82)):
            # for 1st column
            if key == 12:
                self.conf.msg(title[index], color("black"), cloudsoft_bold,
                              44.6, key, 25.1, "topleft")
            # for 2nd-4th column
            else:
                self.conf.msg(title[index], color("black"), cloudsoft_bold,
                              44.6, key, 28.1)
        # content message
        f_class = ("ขวดพลาสติก", "ขวดแก้ว", "กระป๋องอะลูมิเนียม", "รวมคะแนน")
        amount = (self.plastic, self.glass, self.can)
        rating = (self.p_rate, self.g_rate, self.c_rate)
        pointing = ((self.plastic * self.p_rate),
                  (self.glass * self.g_rate),
                  (self.can * self.c_rate))
        sub_class = "คะแนน"
        
        for index, key in enumerate((36.1, 47.1, 58.1, 69.1)):
            self.conf.msg(f_class[index], color("black"), cloudsoft_bold,
                          44.6, 12, key, "topleft")
            self.conf.msg(sub_class, color("black"), cloudsoft_bold, 44.6, 92, key, "topright")

            # exception for display of number
            if key != 69.1:
                self.conf.msg(str(amount[index]), color("black"), cloudsoft_bold,
                              44.6, 42, key+3)
                self.conf.msg(str(rating[index]), color("black"), cloudsoft_bold,
                              44.6, 62, key+3)
                self.conf.msg(str(pointing[index]), color("black"), cloudsoft_bold,
                              44.6, 82, key+3)
                
        self.conf.msg(str(self.result), color("black"), cloudsoft_bold, 44.6, 82, 72.1)

        self.conf.rectangle(color("black"), 12, 66, 80, 1, 0, "topleft") 


        # thank-you message
        thanks = "ขอบคุณที่ใช้บริการ"
        leaving = f"กำลังกลับหน้าหลักในอีก {self.countdown} วินาที"
        self.conf.msg(thanks, color("black"), cloudsoft_bold, 78, 50, 89)
        self.conf.msg(leaving, color("black"), cloudsoft_bold, 40, 50, 96)
        

    def waitkey(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    print("exit done...")
                    self.running = False
                    self.page = 0
                if self.page == 1:
                    self.textbox = ""
                    if event.key == pygame.K_KP_ENTER:
                        self.screen_b()
                        self.page = 2
                        self.digit = 0
                        print(f"currently in page [{self.page}]")
                        
                elif self.page == 2:
                    if event.key == pygame.K_BACKSPACE:
                            if self.digit > 0:
                                self.textbox = self.textbox[:-1]
                                self.digit -= 1
                                
                    if self.digit <= 8:
                        if event.key == pygame.K_KP0:
                            self.textbox = self.textbox + "0"
                            self.digit += 1
                        if event.key == pygame.K_KP1:
                            self.textbox = self.textbox + "1"
                            self.digit += 1
                        if event.key == pygame.K_KP2:
                            self.textbox = self.textbox + "2"
                            self.digit += 1
                        if event.key == pygame.K_KP3:
                            self.textbox = self.textbox + "3"
                            self.digit += 1
                        if event.key == pygame.K_KP4:
                            self.textbox = self.textbox + "4"
                            self.digit += 1
                        if event.key == pygame.K_KP5:
                            self.textbox = self.textbox + "5"
                            self.digit += 1
                        if event.key == pygame.K_KP6:
                            self.textbox = self.textbox + "6"
                            self.digit += 1
                        if event.key == pygame.K_KP7:
                            self.textbox = self.textbox + "7"
                            self.digit += 1
                        if event.key == pygame.K_KP8:
                            self.textbox = self.textbox + "8"
                            self.digit += 1
                        if event.key == pygame.K_KP9:
                            self.textbox = self.textbox + "9"
                            self.digit += 1

                        print(f"currently digit exist : [{self.digit}]")
                        self.screen_b()
                        pygame.display.update()
                    else:
                        print("digit has been limited...")
                        self.digit = 9
                        
                    if self.digit == 9:
                        if event.key == pygame.K_KP_ENTER:
                            self.page = 3
                            print(self.textbox)
                            print(f"currently in page [{self.page}]")
        if self.page == 4:
            while self.countdown:
                self.screen_d()
                pygame.display.update()
                time.sleep(1)
                self.countdown -= 1
            self.conf.spread_sheet(self.textbox, self.plastic, self.glass, self.can, self.result)
            self.screen_a()
            self.page = 1
            print(f"currently in page [{self.page}]")
            self.countdown = 10

            # reset amount at all
            self.plastic = 0
            self.glass = 0
            self.can = 0

    # initital opencv mode (working saparately from waitkey() method)
    def cap_mode(self):
        # define opencv starting...
        self.cap = self.conf.cap_run()

        # opencv while-loop
        while self.cap.isOpened():

            # calling screen_c() 
            self.screen_c()
            pygame.display.update()

            # check key from pygame.event.get() (only work at this method)
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:

                    # if press 0, it will go to screen_a() and reset points at all
                    if event.key == pygame.K_KP0:
                        # closing opencv
                        self.cap.release()

                        # define page to 1
                        self.screen_a()
                        self.page = 1

                        print("done closing page 3")
                        print(f"currently in page [{self.page}]")

                    if event.key == pygame.K_KP_ENTER:
                        # closing opencv
                        self.cap.release()

                        # go to screen_d() when it is enough 
                        self.screen_d()
                        self.page = 4
                        print(f"currently in page [{self.page}]")

                    if event.key == pygame.K_q:
                        # emergency exit
                        self.cap.release()
                        self.running = False
                        
    def run(self):
        self.running = True
        while self.running:
            
            if self.page == 3:
                self.cap_mode()
            else:
                self.waitkey()
                
            pygame.display.update()
        pygame.quit()

if __name__ == "__main__":
    try:
        main = garbage()
        main.run()
    except Exception:
        print()
        print(traceback.format_exc())
        pygame.quit()
