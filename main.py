import io
import random
import sqlite3
import sys
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QWidget

template = '''<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>Form</class>
 <widget class="QWidget" name="Form">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>1170</width>
    <height>764</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>Form</string>
  </property>
  <widget class="QPushButton" name="btn">
   <property name="geometry">
    <rect>
     <x>440</x>
     <y>420</y>
     <width>181</width>
     <height>51</height>
    </rect>
   </property>
   <property name="text">
    <string>случайный кофе</string>
   </property>
  </widget>
  <widget class="QLabel" name="rez">
   <property name="geometry">
    <rect>
     <x>140</x>
     <y>100</y>
     <width>861</width>
     <height>161</height>
    </rect>
   </property>
   <property name="font">
    <font>
     <pointsize>20</pointsize>
    </font>
   </property>
   <property name="text">
    <string/>
   </property>
  </widget>
 </widget>
 <resources/>
 <connections/>
</ui>
'''


class CoffeeMaker(QWidget):
    def __init__(self):
        super().__init__()
        f = io.StringIO(template)
        uic.loadUi(f, self)
        self.btn.clicked.connect(self.random_choice)

    def random_choice(self):
        conn = sqlite3.connect('coffee.sqlite')
        cur = conn.cursor()
        result = cur.execute('''SELECT *
                                FROM coffee
                                WHERE id == ?''', (random.randint(1, 5),)).fetchone()
        self.rez.setText(
            f'''ID: {result[0]}, название сорта: {result[1]}, степень обжарки: {result[2]},
             молотый/в зернах: {result[3]}, описание вкуса: {result[4]}, цена: {result[5]},
              объем упаковки: {result[6]}''')


def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    sys.excepthook = except_hook
    ex = CoffeeMaker()
    ex.show()
    sys.exit(app.exec())
