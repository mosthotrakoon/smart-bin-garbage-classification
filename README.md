# Smart Bin: Garbage Classification System

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=flat&logo=keras&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat&logo=opencv&logoColor=white)
![pygame](https://img.shields.io/badge/pygame-2E7D32?style=flat&logo=python&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00878F?style=flat&logo=arduino&logoColor=white)
![Google Sheets](https://img.shields.io/badge/Google%20Sheets-34A853?style=flat&logo=googlesheets&logoColor=white)
![LINE](https://img.shields.io/badge/LINE%20Bot-00C300?style=flat&logo=line&logoColor=white)
![Senior Project](https://img.shields.io/badge/Senior%20Project-Silpakorn%20University%202023-6A5ACD?style=flat)

**Python (pygame + OpenCV + Keras) · Teachable Machine · Arduino · Google Sheets · LINE Bot**

Senior project, B.Eng. Electronics and Computer System Engineering, Silpakorn University (academic year 2023)
Advisor: Dr. Sopon Phumeechanya

| Team member | Role |
|---|---|
| **Thotrakoon Suksabay** | All software: Python kiosk app, model training and inference, Google Sheets integration, Arduino servo code, LINE Bot |
| Parkron Huayongthong | Hardware build (Arduino wiring and bin construction) |
| Sirapatsorn Plaiduang | Kiosk screen UI design, report writing and project support |

<!-- Add a photo or GIF of the machine here, e.g. ![smart bin](docs/smart_bin.jpg) -->

## Overview

An automatic recycling bin that recognizes the item a user drops in and sorts it into the correct compartment.
It handles three classes: **plastic bottle, glass bottle, and aluminium can**.
Users earn points for every item, and they can check and redeem those points through a LINE Official Account.

## System

```
Numpad (student ID) ─► Python kiosk app ◄─ Webcam (OpenCV)
                              │
                   Keras model (Teachable Machine)
                              │
           ┌──────────────────┼───────────────────┐
           ▼                  ▼                   ▼
   Arduino Uno (Serial)   pygame UI         Google Sheets (gspread)
           │                                      │
   3 × MG996R servos                       LINE Bot (separate service)
```

## This repository

| Path | Description |
|---|---|
| `main.py` | Kiosk app with welcome, student-ID, live prediction, result, and countdown screens |
| `config.py` | Drawing helpers that scale to any screen size, webcam capture, model inference, and Google Sheets logging |
| `properties.py`, `color_pick.py`, `font_name.py` | UI constants |
| `keras_model.h5`, `labels.txt` | Image classifier exported from Teachable Machine |
| `pic/`, `font/` | UI backgrounds and fonts |
| `arduino/smart_bin/smart_bin.ino` | Servo controller sketch |

The LINE Bot (a Flask webhook) was a separate part of the project and is not included here.

## Model

- Trained with Teachable Machine on 1,800 images (600 per class)
- Input is 224 × 224 RGB, normalized to [-1, 1]
- A prediction is counted only when confidence is above 98%
- The system sorted the three trained item types with over 80% accuracy

## Arduino serial protocol (9600 baud)

| Command | Action |
|---|---|
| `1` / `2` | Open / close the front gate |
| `3` / `4` | Swing the middle flap to either side, then return |
| `5` | Swing the back flap, then return |

The servos are attached to pins 8 (front), 9 (middle), and 10 (back).

## Running

```bash
pip install pygame opencv-python tensorflow numpy gspread
python main.py
```

Google Sheets logging needs your own service account key and sheet, set through environment variables:

```bash
export GSHEET_CREDENTIALS=path/to/credentials.json   # defaults to credentials.json
export GSHEET_KEY=<your Google Sheet ID>
```

Never commit the key file. `.gitignore` already excludes `*.json`.

## Limitations

- Accuracy drops on items unlike the training images.
- The bin accepts bottles up to about 25 cm tall (a 600 ml bottle).
- There is a short delay while the model predicts.
