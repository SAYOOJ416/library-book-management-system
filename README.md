# Library Book Management System

A custom Frappe application for managing library members, books, book issue/return workflow, overdue tracking, and fine calculation.

## Tech Stack

* Frappe Framework
* Python
* JavaScript
* MariaDB
* Git / GitHub

## Features

* Manage library members
* Mark members as active or inactive
* Manage books with title, author, loan period, and availability status
* Issue available books to active members
* Automatically calculate due date based on the book loan period
* Prevent inactive members from borrowing books
* Prevent already issued books from being issued again
* Limit each member to a maximum of 3 issued books
* Prevent members with overdue books from borrowing another book
* Return book workflow with automatic fine calculation
* Automatically mark returned books as Available
* Overdue Books Report showing overdue days and fine if returned today

## DocTypes

* Library Member
* Library Book
* Book Issue
* Library Settings

## Business Rules

* Only active members can borrow books.
* Only books with status `Available` can be issued.
* A member can borrow a maximum of 3 books at a time.
* A member with an overdue book cannot borrow another book until the overdue book is returned.
* A book that is already issued cannot be issued again.
* When a book is returned, its status automatically changes to `Available`.

## Fine Calculation

Fine is calculated only when a book is returned after the due date.

Assumption:

* Fine rate is fixed at ₹10 per overdue day.

Formula:

```text
Fine = Days Overdue × ₹10
```

Example:

```text
Days Overdue = 4
Fine = 4 × 10 = ₹40
```

## Overdue Books Report

The Overdue Books Report lists all currently overdue books where:

* Book Issue status is `Issued`
* Due Date is before today

The report shows:

* Member
* Member Name
* Book
* Book Title
* Issue Date
* Due Date
* Days Overdue
* Fine If Returned Today

## Assumptions

* Book Issue is not submittable.
* Book Issue uses status flow: `Issued → Returned`.
* Fine rate is fixed at ₹10 per overdue day.
* Maximum books allowed per member is 3.
* Each Library Book record represents one borrowable copy.
* Issued Book Issue records should not be deleted before returning the book.

## Installation

```bash
bench get-app https://github.com/YOUR_USERNAME/frappe-library-management.git
bench --site your-site-name install-app library_management
bench --site your-site-name migrate
bench restart
```

Replace `YOUR_USERNAME` with your GitHub username.

## Usage

1. Create Library Settings.
2. Create Library Members.
3. Create Library Books.
4. Create a Book Issue to issue a book.
5. Use the Return Book button to return a book.
6. Open Overdue Books Report to view overdue books and fines.

## License

MIT
