from PyQt6.QtWidgets import *
from gui import *
import csv

class VotingApplication(QMainWindow, Ui_VotingApplication):
    def __init__(self):
        """
        Initializes the program.
        Checks if submit button is clicked.
        Checks if check votes button is clicked.
        Checks if reset votes button is clicked.
        Does not return a value.
        """
        super().__init__()
        self.setupUi(self)

        self.submit_pushButton.clicked.connect(lambda : self.submit())
        self.checkVotes_pushButton.clicked.connect(lambda: self.showVotes())
        self.resetVotes_pushButton.clicked.connect(lambda: self.resetVotes())

    def submit(self):
        """
        Called in __init__ when submit button is clicked.
        Gets user's ID and checks what candidate is selected to vote for.
        Checks to make sure appropriate information is entered/selected.
        Creates csv file to store vote data.
        Checks if user ID already exists.
        Tallies total votes for each candidate.
        Does not return a value.
        """
        userID = self.id_input.text().strip() #Gets the user entered ID
        if self.John_radioButton.isChecked(): #Checks if John is selected
            vote = 'John' #Sets vote to John
        elif self.Jane_radioButton.isChecked(): #Checks if Jane is selected
            vote = 'Jane' #Sets vote to Jane
        else:
            vote = 'NA' #Sets vote to NA

        if len(userID) != 4 or not userID.isdigit(): #Checks if user ID isn't 4 digits or not a number
            self.submit_label.setText("Please enter a valid 4 digit ID")
            self.submit_label.setStyleSheet("color: red")
        elif vote == 'NA': #Checks if a candidate is selected
            self.submit_label.setText("Choose a candidate!")
            self.submit_label.setStyleSheet("color: red")
        elif len(userID) != 4 and not userID.isdigit() and vote == 'NA':
            #Checks if user ID isn't 4 digits, is not a number, and a candidate is selected
            self.submit_label.setText("Please enter a valid 4 digit ID and select a candidate!")
            self.submit_label.setStyleSheet("color: red")
        else:
            csv_file = "votes.csv" #Creates a csv file
            info_dictionary = {'ID': userID, 'vote': vote} #Creates dictionary with userID and vote

            with open(csv_file, mode='a+', newline='') as file: #Opens csv file in append + read mode
                file.seek(0) #Sets focus to start of csv file

                reader = csv.reader(file) #Reads the csv file
                dict_reader = csv.DictReader(file)
                exists = False  #Default to header not existing
                user_ID_exists = False #Default to ID being new

                for row in reader: #Checks each row in csv file for heading
                    if row == ['ID', 'vote']:
                        exists = True #Sets exist to true if header exists
                        break #Breaks if header exists

                file.seek(0) #Sets focus to start of csv file

                for row in dict_reader:  #Checks each row for duplicate
                    if row.get("ID") == userID:  #Checks if userID already exist
                        user_ID_exists = True #Sets userID to already existing
                        break

                writer = csv.DictWriter(file, fieldnames=info_dictionary.keys())  # Gets ID and Vote
                if user_ID_exists: #Checks if user already voted
                    self.submit_label.setText("Already voted!")
                    self.submit_label.setStyleSheet("color: red")
                else:
                    if exists: #If there is a header, won't write another
                        writer.writerow(info_dictionary) #Writes credentials
                        self.id_input.clear() #Clears user input
                        self.submit_label.setText("Vote Recorded!")
                        self.submit_label.setStyleSheet("color: green")
                    else: #If there isn't a header, will write the header
                        writer.writeheader() #Writes header
                        writer.writerow(info_dictionary) #Writes credentials
                        self.id_input.clear() #Clears user input
                        self.submit_label.setText("Vote Recorded!")
                        self.submit_label.setStyleSheet("color: green")

    def showVotes(self):
        """
        Called in __init__ when show vote button is clicked.
        Creates csv file.
        Checks each row in csv file for votes
        Tallies total votes for each candidate and displays information.
        Does not return a value.
        """
        csv_file = "votes.csv" #Creates csv file
        john_votes = 0 #Defaults John's votes to 0
        jane_votes = 0 #Defaults Jane's votes to 0

        with open(csv_file, mode='r', newline='') as file: #Opens csv file in read mode
            reader = csv.DictReader(file) #Reads the csv file
            for row in reader: #Checks each row in reader
                if row.get('vote') == 'John':
                    john_votes += 1 #Adds 1 vote to John
                elif row.get('vote') == 'Jane':
                    jane_votes += 1 #Adds 1 vote to Jane

        self.submit_label.setText("John Votes: " + str(john_votes) + " | Jane Votes: " + str(jane_votes))
        #Displays votes
        self.submit_label.setStyleSheet("")

    def resetVotes(self):
        """
        Called in __init__ when reset vote button is clicked.
        Creates a csv file.
        Opens the csv file in write mode and closes to wipe the file, "resetting" the votes.
        Does not return a value.
        """
        csv_file = "votes.csv" #Creates csv file
        with open(csv_file, mode='w', newline='') as file: #Opens csv file in write mode
            pass #Passes to clear file
        self.submit_label.setText("Reset Votes!")
        self.submit_label.setStyleSheet("")