import random
import sys


from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMainWindow


dice = []
dice_art =  {
    1: (
              "┌─────────┐",
              "│         │",
              "│    ●    │",
              "│         │",
              "└─────────┘"),
          2: (
              "┌─────────┐",
              "│ ●       │",
              "│         │",
              "│      ●  │",
              "└─────────┘"),
          3: (
              "┌─────────┐",
              "│ ●       │",
              "│    ●    │",
              "│      ●  │",
              "└─────────┘"),
          4: (
              "┌─────────┐",
              "│ ●    ●  │",
              "│         │",
              "│ ●    ●  │",
              "└─────────┘"),
          5: (
              "┌─────────┐",
              "│ ●    ●  │",
              "│    ●    │",
              "│ ●    ●  │",
              "└─────────┘"),
          6: (
              "┌─────────┐",
              "│ ●    ●  │",
              "│ ●    ●  │",
              "│ ●    ●  │",
              "└─────────┘")
}

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dice Roller")
        self.setGeometry(300, 300, 400, 300)

        self.input = QLineEdit(self)
        self.input.setPlaceholderText("Enter number of dice")

        self.button = QPushButton("Roll dice", self)
        self.button.clicked.connect(self.Roll_dice)

        self.label = QLabel("Dice Roller", self)

        self.init_ui()



    def init_ui(self):
        vbox = QVBoxLayout()
        vbox.addWidget(self.input)
        vbox.addWidget(self.button)
        vbox.addWidget(self.label)
        self.setLayout(vbox)

        self.setStyleSheet("""
            QPushButton, QLabel, QLineEdit{
                padding: 10px;
                font-weight: bold;
                font-family: calibri;
                }
            QPushButton{
                font-size: 20px;
                }
            QLabel{
                font-size: 10px;
                background-color: hsl(200, 100%, 85%);
                text-align: center;
                font-family:Courier;
                }
                """)

    def Roll_dice(self):
        try:
            self.total = 0
            self.text = ""
            dice.clear()
            number_of_dice = int(self.input.text())
            for die in range(number_of_dice):
                dice.append(random.randint(1, 6))

            for die in dice:
                self.total += die

            for line in range(5):
                for die in dice:
                    self.text += (dice_art.get(die)[line] + "")
                self.text += "\n"

            print(self.text)
            print(dice)
            print(f"Total:  {self.total}")
            self.label.setText(str(self.text) + '\n' + str(dice)+ "\n" + "Total: " + str(self.total))

        except ValueError:
            self.label.setText("Please enter a number")
        except Exception:
            self.label.setText("Something went wrong. Please check and try again")




def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())



if __name__ == "__main__":
    main()



