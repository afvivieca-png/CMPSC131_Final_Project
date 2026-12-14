FinTrack

This blog follows my development of FinTrack – a personal finance programme. For each blog post, I explain a problem I faced, and detail how I solved it. Alongside this I provide details of what I learnt.

Blog 1 – Transaction and BudgetTracker

Date: 2026/11/22

Milestone: M1

Problem

An early problem I had to overcome was defining which data should be held within the Transaction class and which functionality should be part of the BudgetTracker class.

What I did

I defined a Transaction class (with date, description, category and amount data) and a BudgetTracker class to hold lists of Transactions along with a dictionary of budgets.

What I learnt

I learnt that classes are useful for structuring data and functionality. Each Transaction corresponds to a single item of financial data. BudgetTracker controls the processing of transactions.

Solution

I divided up the Transaction data from the functionality used to process and analyse data.

Blog 2 – Parsing transaction data

Date:2026/11/23

Milestone: M1

Problem

To process transaction data from a text file I had to parse each line of data into individual pieces of information. I also had to convert the amount (held as a string) to a number (float) so that I could carry out numerical analysis.

What I did

I used Python’s open function to access a text file. Then I used string functions (split and strip) to parse the data.

What I learnt

I learnt that text data is initially imported as strings. To allow further processing (for example for numerical analysis) numeric strings need to be converted to numbers.

Solution

I generated Transaction objects from the parsed data. Using exception handling I ignored any lines of data which contained incorrectly formatted information.

Blog 3 – Category and budget totals

Date:2026/11/28

Milestone: M2

Problem

Rather than having to define separate variables for each category to calculate totals for each, I needed to devise a way of automatically Calculating Category Totals.

What I did

I used a dictionary to hold category names (as keys) and their associated total (as values).

What I learnt

I learnt that dictionaries can be effectively used to store and easily modify information. This was particularly helpful during processing of transactions.

Solution

I wrote a category_totals() method which checked if a category was already present in the dictionary. If it was, the amount for that category was added to the existing total. If not, a new entry was added to the dictionary for that category.

Blog 4 – Monthly matrix

Date:2026/11/29

Milestone: M2

Problem

Producing the monthly matrix proved difficult as I had to categorise transactions according to both category and month.

What I did

First I produced a list of categories. I then made a new row of 12 cells for each category.

What I learnt

I learnt how to use two dimensional lists. I also learnt how to use multiple loops to modify and output information in both rows and columns.

Solution

Using the date from each Transaction I identified which month a transaction fell in. I then updated the relevant cell in the matrix.

Blog 5 – Refund matching and searching for dates

Date:2026/11/30

Milestone: M3

Problem

Two of the harder tasks that I completed were adding functionality to match refunds (using a two pointer approach) and searching for dates (using a recursively defined binary search approach).

What I did

For matching refunds – I ordered the Transactions by amount. I then used two pointers (one at either end of the ordered list) to assist with matching.

For searching for dates – I ordered Transactions by date. I then developed a recursively defined function to successively sub-divide the section of data to be searched.

What I learnt

I learnt that ordering data can help to improve the efficiency of some processes (such as searching). I also learnt how functions can call themselves (recursion) to successively search through reduced sections of data.

Solution

I added functionality to match refunds – finding pairs of amounts which roughly offset each other. I also added functionality to perform a recursive binary search to locate Transactions by date. To fully satisfy this requirement I also checked surrounding Transactions to identify all Transactions for a specific date.

Blog 6 – Storing and retrieving data – and Exporting Reports

Date:2026/12/12

Milestone: M3

Problem

I needed to enable transactions and budget information to be stored (and later reloaded). I also needed to generate an exportable report.

What I did

I used functions to write to files to store both transaction and budget data. Later I read from files to reload this data.

What I learnt

I learnt that data can be stored (and accessed later) using files. I also recognised the importance of maintaining the same structure for both storing and reloading data.

Solution

I developed three functions – save_session(), load_session() and export_report(). I verified that I could successfully store and reload data. I also confirmed that the exported report correctly included both category totals and the monthly matrix.

Reflection

Working on FinTrack enabled me to see how various elements of Python can be combined to produce useful software.

Amongst the most difficult tasks were structuring data using classes; producing the monthly matrix; and adding functionality to search for data. Other skills that I developed included working with text files, and dealing with incorrectly formatted data. I also learnt how to divide up a programme into a range of sub-functions.

Overall, this project supported my learning about Python. It also illustrated how basic programming techniques can be used in practice – for instance in developing a programme to help manage personal finances.

