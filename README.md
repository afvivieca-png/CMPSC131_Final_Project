# CMPSC131_Final_Project
FinTrack

FinTrack is a command line based Python programme which enables users to track their finances. Users can add transactions, analyse expenditure, set budgets and detect potential money to reclaim. Reports can then be produced.
Various Python programming techniques are used within this project including classes, functions, conditionals, lists, dictionaries, file input/output, sorting and recursion as well as searching.

Features

FinTrack provides the following functionality:

Load Transactions – Read transactions from a text file and store as Transaction objects.
View Transactions – View all transactions in a tabular format.
Add Transactions – Add new transactions (date, description, category and value).
Category Summary – Sum transactions for each category.
Set Budget – Set budgets for different categories. Exceeding budgets are highlighted.
Monthly Matrix – Show summed transactions for each category for each of the 12 months.
Refund Matches – Detect potential sets of transactions corresponding to both a purchase and a refund (using a two-pointer approach).

Search by Date – Search for transactions entered on particular dates (using recursive binary search).
Export Report – Generate a text file providing category summary details together with the monthly matrix.
Save Session – Store transactions and set budgets to a text file.
Load Session – Load previously saved transactions and budgets.

Technologies & Python

Only the standard Python facilities are used – no extra libraries are needed.
Python Feature FinTrack Use
Variables and expressions To perform calculations relating to transactions and budgets.
Functions To structure code
Conditionals To check user inputs and compare against set budgets
For loops To process transactions and produce reports
While loops To display the menu and validate user entries
Strings To analyse and format transactions
Lists To hold Transaction objects
Dictionaries To keep track of sums per category and set budgets
Two dimensional lists To construct the monthly matrix
Sorting To sort transactions (by both value and date)
Two-pointer approach To locate potential purchase/refund transaction matches
Recursion To carry out date-based binary searches
File input/output To import and export data
Classes To define Transaction objects and handle financial data

Project layout:

FinTrack/

main.py
transactions.txt
saved_session.txt
README.md
JOURNAL.md
demo/
01_loading_transactions.png
02_category_summary.png
03_monthly_matrix.png
04_refund_matches.png
05_date_search.png
06_save_load.png

(Note: Screenshots should be taken of the FinTrack programme as part of the demo.)

Requirements

Computer with Python 3 installed.
Text editor (or Python Integrated Development Environment – IDE).
Initial transactions text file (transactions.txt).
No further Python libraries are needed.

How to run:

1.Download (or git clone) FinTrack.
2.Open the FinTrack project folder (either via a Python IDE or terminal).
3.Ensure that both main.py and transactions.txt are in the same folder.
4.Then type into a terminal:

python main.py

The FinTrack menu will be displayed. Select options by entering the relevant number.
Menu Options

Option Command Action

1 Load transactions Import transactions from a file
2 View transactions View all transactions
3 Add transaction Add a new transaction
4 Category summary View category summaries and check if budgets have been exceeded
5 Monthly matrix View summed transactions for each category per month
6 Set budget Define (or amend) budgets for specific categories
7 Refund matches Locate potential purchase/refund transaction combinations
8 Search by date Search for transactions entered on specific dates (using recursive binary search)
9 Export report Generate a text file report
10 Save session Save transactions and budgets
11 Load session Import previously saved transactions and budgets
12 Quit Exit programme
Transaction file
The initial transactions text file uses a comma separated format.
Each line has the following format:
MM/DD/YYYY,description,category,amount

For example:
01/05/2026,Grocery shopping,Food,-125.50
01/10/2026,Gas station,Transportation,-45.00
01/15/2026,Monthly salary,Income,2500.00
02/03/2026,Restaurant,Dining,-65.00

Negative values indicate money spent – positive values indicate money received (or money reclaimed).
Rather than using the CSV module, the programme uses Python string functions (such as split and strip) to process each line of the transactions file.
Algorithms

Two-pointer refund matching

To detect potential purchase/refund transaction matches, transactions are first sorted. Two pointers are then initialised – one at the start of the list and one at the end.
Depending on whether the combined value of the two transactions is negative, positive or close to zero, the pointers are advanced (or moved back). This technique allows potential matches to be found without having to use nested loops.

Recursive Binary Search

For searching for transactions entered on specific dates, transactions are first ordered by date. Recursive binary search is then used to search for transactions with dates matching those specified by the user.
Once suitable transactions have been identified, adjacent transactions are examined to locate any further transactions entered on the same date.

Saving & loading

Users can use FinTrack to save both transactions and budgets to a text file.
Two parts make up the saved session:
TRANSACTIONS and BUDGETS.

The Load Session function reads these parts to re-import saved data.
Separately, the Export Report function generates another text file which summarises category data along with budget details and the monthly matrix.
Issues and constraints
FinTrack is a console based programme – no graphical interface is provided.
Neither transaction descriptions nor categories should include commas (since the programme uses commas to split data).

Financial data is saved in text files.
While refund matches can be detected, the programme does not confirm that matched transactions are linked.
Budgets are saved per category – rather than for each individual calendar month.
Net values (both negative for money spent and positive for money received/reclaimed) are shown in the monthly matrix. FinTrack does not link to actual bank accounts.
This programme is for private study only.

Project aim

FinTrack shows how various Python features can be used to develop a useful console based programme.
Basic programming principles are applied to support users in managing their finances. Additional functionality demonstrated includes reading from and writing to files, searching for data, sorting data and using classes to define objects.