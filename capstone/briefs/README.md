# The capstone briefs

Choose one of these four business cases for your capstone, or pitch your own. Each brief gives the stakeholder and their request in their own words, the users, the decision and its deadline, what the stakeholder did not say, the data and its licence (or the kit script that makes it), the known problems of the data, a suggested second check for your main number, what you must build, what is out of scope, the route for an 8 GB laptop, the cost, three Stretch ideas and what your defence must show.

| Brief | The request | The stakeholder | The data |
|---|---|---|---|
| [Bike share](bike-share.md) | "Bikes are never where people want them in the morning. Where should the vans go?" | The operations manager of a city bike-share scheme | London's cycle hire journeys (Transport for London), one month, about 863,000 journeys, terms based on the Open Government Licence 2.0 |
| [Flight delays](flight-delays.md) | "Customers say we are always late. Which routes and causes should we fix first?" | The head of operations of an airline | US Reporting Carrier On-Time Performance (Bureau of Transportation Statistics), one month, about 570,000 flights, public domain |
| [Hotel cancellations](hotel-cancellations.md) | "Too many bookings are cancelled. Should we change the deposit rules?" | The revenue manager of a group with a city hotel and a resort hotel | Hotel booking demand datasets (Antonio, de Almeida and Nunes, *Data in Brief*, 2019), 119,390 bookings, CC BY 4.0 |
| [Staff turnover](staff-turnover.md) | "We keep losing people. Who is leaving and what do we fix first?" | The people director of a grocery home-delivery company | Made by the kit script `make_staff.py`, different for every student, invented people |

How they differ:

- **Hotel cancellations** is one download of 1.4 MB, and **staff turnover** is one command with no internet. Your mentor may suggest one of them if you are at the Guided level.
- **Bike share** has the most rows and a time-of-day question. Its hard part is turning journeys into a net flow of bikes per station and hour.
- **Flight delays** has the widest file (110 columns). Its hard part is choosing the columns you need and defining "late" the way the publisher does.
- **Staff turnover** has no row for "headcount". Its hard part is working out who was employed on each day from hire and leave dates.

If two briefs appeal to you, pick the one whose stakeholder's decision you understand best. You interview that person next, in CP1 task 8: your mentor plays the stakeholder, and answers what you ask. The brief gives you only what the stakeholder wrote down.

## What every brief asks you to build

Whichever brief you choose, your plan covers the nine required parts in the [capstone README](../README.md#the-nine-required-parts). In short, every brief needs:

- a star in SQL Server (database `capstone`) or in a lakehouse, with a stated grain, reconciled to the raw files;
- a Power BI model saved as a project, with every measure tested against SQL in DAX query view;
- a Python analysis that gives an interval or a test for the main finding;
- a report that two people have used, with an accessibility pass and a phone layout, published while your Fabric trial runs or shown on the Desktop-only route;
- the main number checked a second way, outside your model;
- two extensions built with a coding agent in week 26;
- a recommendation: the two-page report, the talk and the defence.

## Pitch your own case

You may bring your own case instead, if it passes the five tests in the [capstone README](../README.md#your-own-case-the-tests): a licence that allows a paid course, quoted from the publisher; no real personal data; reachable without a sign-in; about 1 GB or less; a decision a real manager could take.

### Before you pitch: check the data by hand

1. **It answers.** Run `curl -s -o /dev/null -w "%{http_code} %{size_download}\n" "<data address>"`. You should see `200` and a size in bytes.
2. **It is data.** Run `curl -s "<data address>" | head -c 800`. You should see CSV or JSON, not an HTML web page.
3. **You may use it.** Find the licence on the publisher's own site, and copy its key sentence. Look for "non-commercial", "all rights reserved", "no redistribution" or "personal use only": each one fails the test.
4. **It has a decision in it.** Find the measure, the dates and one way to compare groups.

### What makes a pitch too big or not your own

- More than two datasets, or a dataset over about 1 GB.
- Data that needs a paid plan, an account other people cannot get, or a scraper.
- A dataset a course project already used, with the same question as the project (retail sales, web events, cricket, an A/B test, a finance ledger, subscription churn). Choose new data or a new question.
- An idea the course has not taught that no 1-hour learn card can cover, such as a new language or a machine-learning model as the main answer.

### How to pitch

In CP1 task 7, write `Brief: own case` in the top lines of your `capstone/PLAN.md`, fill in `## Business case`, and run the `curl` check above. Show your mentor the same day. Your mentor tells you early if the case fails a test, and may suggest one of the four briefs instead.
