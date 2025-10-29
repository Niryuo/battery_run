import subprocess
from db import *
from quiz import *
import os

app = QtWidgets.QApplication([])
winreg = uic.loadUi('registration.ui')
winlog = uic.loadUi('login.ui')
winwelcome = uic.loadUi('welcome.ui')
winstats = uic.loadUi('stats.ui')

con = sqlite3.connect('users.db')
create_db(con)

#саве эмэил
current_user_email = ""

def upgrade_schema():
    try:
        con.execute("ALTER TABLE reg_users ADD COLUMN details INTEGER DEFAULT 0")
    except: pass
    try:
        con.execute("ALTER TABLE reg_users ADD COLUMN record INTEGER DEFAULT 0")
    except: pass
upgrade_schema()

def openmenu():
    wintest.close()
    winwelcome.show()

def opentest():
    winwelcome.close()
    wintest.show()
    load_question()

def openlogin():
    winreg.close()
    winlog.show()

def open_stats():
    cur = con.cursor()
    cur.execute("SELECT lname, fname, details, record FROM reg_users WHERE email = ?", (current_user_email,))
    user = cur.fetchone()

    text = f"Пользователь: {user[0]} {user[1]}\n"
    text += f"Собрано деталей всего: {user[2]}\n"
    text += f"Рекорд по очкам: {user[3]}"

    winstats.labelStats.setText(text)
    winwelcome.close()
    winstats.show()

def register():
    lname = winreg.lineEdit.text()
    fname = winreg.lineEdit_2.text()
    email = winreg.lineEdit_3.text()
    password = winreg.lineEdit_4.text()
    confirm_password = winreg.lineEdit_5.text()

    if not lname or not fname or not email or not password:
        QtWidgets.QMessageBox.warning(winreg, 'Ошибка', 'Заполните все поля')
        return

    if password == confirm_password and password != '':
        try:
            if find_user_email(con, email):
                QtWidgets.QMessageBox.warning(winreg, "Ошибка", "Email уже существует")
                return

            insert(con, lname, fname, email, password)
            QtWidgets.QMessageBox.information(winreg, 'Ура', 'Регистрация успешна')
            winreg.close()
            winlog.show()

        except:
            QtWidgets.QMessageBox.critical(winreg, "Ошибка", "Ошибка регистрации")
    else:
        QtWidgets.QMessageBox.warning(winreg, 'Ошибка', 'Пароли не совпадают')

def login():
    global current_user_email
    email = winlog.lineEdit.text()
    password = winlog.lineEdit_2.text()

    if not email or not password:
        QtWidgets.QMessageBox.warning(winlog, 'Ошибка', 'Заполните все поля')
        return

    user = select(con, email, password)
    if user and check_password(hash_password(password), password):
        QtWidgets.QMessageBox.information(winlog, 'Ура', 'Вход выполнен')
        winlog.close()
        winwelcome.show()
        current_user_email = email
    else:
        QtWidgets.QMessageBox.warning(winlog, 'Ошибка', 'Неверный email или пароль')

def launch_game():
    with open("current_user.txt", "w") as f:
        f.write(current_user_email)
    subprocess.run(["python", "game.py"])

winreg.pushregButton.clicked.connect(register)
winlog.pushlogButton.clicked.connect(login)
winwelcome.pushtestButton.clicked.connect(opentest)
wintest.pushmenuButton.clicked.connect(openmenu)
winwelcome.pushgameButton.clicked.connect(launch_game)
winwelcome.pushButton.clicked.connect(open_stats)
winstats.pushBackButton.clicked.connect(lambda: (winstats.close(), winwelcome.show()))
winreg.pushButtonlog.clicked.connect(openlogin)

winreg.show()
exit(app.exec())