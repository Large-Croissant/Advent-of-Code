# Day 2: I Was Told There Would Be No Math
## Part 1
The elves are running low on wrapping paper, and so they need to submit an order for more. They have a list of the dimensions (length `l`, width `w`, and height `h`) of each present, and only want to order exactly as much as they need.

Fortunately, every present is a box (a perfect right rectangular prism), which makes calculating the required wrapping paper for each gift a little easier: find the surface area of the box, which is $2\times l\times w + 2\times w\times h + 2\times h\times l$. The elves also need a little extra paper for each present: the area of the smallest side.

For example:

- A present with dimensions $2 \times 3 \times 4$ requires $2 \times 6 + 2 \times 12 + 2 \times 8 = 52$ square feet of wrapping paper plus `6` square feet of slack, for a total of `58` square feet.
- A present with dimensions $1 \times 1 \times 10$ requires $2 \times 1 + 2 \times 10 + 2 \times 10 = 42$ square feet of wrapping paper plus `1` square foot of slack, for a total of `43` square feet.

All numbers in the elves' list are in feet. How many total square feet of wrapping paper should they order?