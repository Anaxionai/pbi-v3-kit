# SalesBoard wireframe

<!-- P6 task 8. Plan the report before you build it. "This fiscal year" is 'Date'[fiscal_year] 2012: 1 April to 9 December 2011. -->

## Questions

- **Q1:** Is revenue this fiscal year so far ahead of the same days last year, and by how much?
- **Q2:** Which three countries brought the most revenue after the United Kingdom?
- **Q3:** In which month of this fiscal year did revenue miss its target by the most?
- **Q4:** Who is the biggest customer in Germany, what did they buy most, and when did they last order?
- **Q5:** If you rank the countries by orders instead of revenue, which country is second?

## Questions to measures

<!-- TODO(task 8): for each question, the measure or measures (from your measures/*.dax files), the visual type and why that chart fits the job. -->
<!-- Q2 and Q5 rank named customers' countries only: `Unknown` is P3's unknown customer -1 (lines with no customer id), not a country. -->

| Question | Measure or measures | Filter | Visual type | Why that chart |
|---|---|---|---|---|
| Q1 | | `'Date'[fiscal_year]` = 2012 | | |
| Q2 | | `'Date'[fiscal_year]` = 2012; `Customer[country]` is not `Unknown` | | |
| Q3 | | `'Date'[fiscal_year]` = 2012 | | |
| Q4 | | `'Date'[fiscal_year]` = 2012 | | |
| Q5 | | `'Date'[fiscal_year]` = 2012; `Customer[country]` is not `Unknown` | | |

## Executive page

<!-- TODO(task 8): draw the page on the grid below: what goes in each cell, Q1's answer top left. -->

Grid: 1280 × 720 pixels, 24-pixel margins, 16-pixel gaps, four columns 296 pixels wide. Rows: a title band (48 pixels) with the fiscal year slicer, a KPI row (112), two chart rows (232 each).

| Row (height) | Column 1 (296) | Column 2 (296) | Column 3 (296) | Column 4 (296) |
|---|---|---|---|---|
| Title band (48) | | | | |
| KPI row (112) | | | | |
| Chart row 1 (232) | | | | |
| Chart row 2 (232) | | | | |

## Customer page

<!-- TODO(task 8): each visual of the drillthrough page and the question it helps answer. -->

## Country tooltip

<!-- TODO(task 8): each visual of the tooltip page and the question it helps answer. -->

## To add

<!-- TODO(task 8): every measure or column the table above needs that your measures/*.dax files do not have yet, and what it will do. -->

## Left out

<!-- TODO(task 8): three things the executive page will not show, and why. -->
