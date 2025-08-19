import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QGridLayout, QMessageBox

class TicTacToe(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tic Tac Toe - PyQt6")
        self.setGeometry(200, 200, 300, 300)
        
        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        
        grid = QGridLayout()
        self.setLayout(grid)
        
        for row in range(3):
            for col in range(3):
                button = QPushButton("")
                button.setFixedSize(100, 100)
                button.setStyleSheet("font-size: 24px; font-weight: bold;")
                button.clicked.connect(lambda checked, r=row, c=col: self.handle_click(r, c))
                grid.addWidget(button, row, col)
                self.buttons[row][col] = button
    
    def handle_click(self, row, col):
        if self.buttons[row][col].text() == "":
            self.buttons[row][col].setText(self.current_player)
            if self.check_winner():
                QMessageBox.information(self, "Game Over", f"Player {self.current_player} wins!")
                self.reset_game()
                return
            if self.is_draw():
                QMessageBox.information(self, "Game Over", "It's a Draw!")
                self.reset_game()
                return
            self.current_player = "O" if self.current_player == "X" else "X"
    
    def check_winner(self):
        # Rows
        for row in self.buttons:
            if row[0].text() == row[1].text() == row[2].text() != "":
                return True
        # Columns
        for col in range(3):
            if self.buttons[0][col].text() == self.buttons[1][col].text() == self.buttons[2][col].text() != "":
                return True
        # Diagonals
        if self.buttons[0][0].text() == self.buttons[1][1].text() == self.buttons[2][2].text() != "":
            return True
        if self.buttons[0][2].text() == self.buttons[1][1].text() == self.buttons[2][0].text() != "":
            return True
        return False
    
    def is_draw(self):
        return all(self.buttons[row][col].text() != "" for row in range(3) for col in range(3))
    
    def reset_game(self):
        for row in range(3):
            for col in range(3):
                self.buttons[row][col].setText("")
        self.current_player = "X"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TicTacToe()
    window.show()
    sys.exit(app.exec())
