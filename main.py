from VotingApplication import *


def main():
    application = QApplication([])
    window = VotingApplication()
    window.show()
    window.setFixedSize(window.size())
    application.exec()

if __name__ == '__main__':
    main()