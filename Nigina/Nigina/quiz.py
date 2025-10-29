from PyQt5 import QtWidgets, uic
import random

app = QtWidgets.QApplication([])
wintest = uic.loadUi("test.ui")

questions = [
    {"question": "Что из перечисленного не входит в легкую атлетику?",
     "options": ["Метание молота", "Бег с препятствиями", "Плавание"],
     "answer": "Плавание"},

    {"question": "Где появились олимпийские игры?",
     "options": ["В Риме", "В Португалии", "В Греции"],
     "answer": "В Греции"},

    {"question": "Сколько видов спорта входит в олимпийские игры?",
     "options": ["40", "5", "55"],
     "answer": "40"},

    {"question": "Сколько километров бывает марафон?",
     "options": ["86", "12", "42"],
     "answer": "42"},

    {"question": "Какое минимальное количество попыток дается в соревнованиях по прыжкам в длину?",
     "options": ["5", "3", "6"],
     "answer": "3"},

    {"question": "Сколько олимпийских колец?",
     "options": ["5", "20", "4"],
     "answer": "5"},

    {"question": "Какая длина стандартной беговой дорожки для соревнований?",
     "options": ["100м", "200м", "400м"],
     "answer": "400м"},

    {"question": "Как называется бег с прыжками через барьеры?",
     "options": ["Бег оп оп", "Спринт", "Бег с барьерами"],
     "answer": "Бег с барьерами"},

    {"question": "Какая техника используется в метании молота для достижения максимального результата?",
     "options": ["Вращение", "Разбег", "Ускорение"],
     "answer": "Вращение"},

    {"question": "Какой мировой рекорд по прыжкам в длину держится уже более 30 лет?",
     "options": ["8.95м", "12.55м", "46м", "18.72м"],
     "answer": "8.95м"},

    # 🔋 Тематика электроники/техники:
    {"question": "Что из этого является источником постоянного тока?",
     "options": ["Розетка", "Батарейка", "Генератор"],
     "answer": "Батарейка"},

    {"question": "Как называется накопитель электрического заряда?",
     "options": ["Резистор", "Конденсатор", "Трансформатор"],
     "answer": "Конденсатор"},

    {"question": "Какой компонент ограничивает силу тока в цепи?",
     "options": ["Диод", "Резистор", "Лампа"],
     "answer": "Резистор"},

    {"question": "Какой прибор измеряет напряжение?",
     "options": ["Амперметр", "Вольтметр", "Осциллограф"],
     "answer": "Вольтметр"},

    {"question": "Что используется для преобразования переменного тока в постоянный?",
     "options": ["Диодный мост", "Катушка", "Батарея"],
     "answer": "Диодный мост"}
]

random.shuffle(questions)

current_index = 0
score = 0

def load_question():
    global current_index
    wintest.pushmenuButton.hide()
    wintest.pushmenuButton_2.hide()

    if current_index < len(questions):
        question = questions[current_index]
        wintest.label_3.setText(question["question"])
        wintest.radioButton_1.setText(question["options"][0])
        wintest.radioButton_2.setText(question["options"][1])
        wintest.radioButton_3.setText(question["options"][2])
        wintest.radioButton_1.show()
        wintest.radioButton_2.show()
        wintest.radioButton_3.show()
        wintest.pushnextButton.show()
        wintest.pushbackButton.show()
    else:
        show_score()

def show_score():
    global score
    wintest.label_3.setText(f"Ваш результат: {score} из {len(questions)}")
    wintest.radioButton_1.hide()
    wintest.radioButton_2.hide()
    wintest.radioButton_3.hide()
    wintest.pushnextButton.hide()
    wintest.pushbackButton.hide()
    wintest.pushmenuButton.show()
    wintest.pushmenuButton_2.show()

def check_answer():
    global score, current_index
    selected_option = None

    if wintest.radioButton_1.isChecked():
        selected_option = wintest.radioButton_1.text()
    elif wintest.radioButton_2.isChecked():
        selected_option = wintest.radioButton_2.text()
    elif wintest.radioButton_3.isChecked():
        selected_option = wintest.radioButton_3.text()
    if selected_option == questions[current_index]["answer"]:
        score += 1

    current_index += 1
    load_question()
    wintest.radioButton_1.setChecked(False)
    wintest.radioButton_2.setChecked(False)
    wintest.radioButton_3.setChecked(False)

def back():
    global score, current_index
    if current_index > 0:
        current_index -= 1
        load_question()
        score -= 1

def restart_test():
    global current_index, score
    random.shuffle(questions)
    current_index = 0
    score = 0
    load_question()

wintest.pushnextButton.clicked.connect(check_answer)
wintest.pushbackButton.clicked.connect(back)
wintest.pushmenuButton_2.clicked.connect(restart_test)

load_question()
