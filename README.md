Windows Server 2016 loses its regular security updates on 12 January 2027, and Python 3.11 around the end of October. About 560 other versions of software, devices and online services reach the same point during 2027. This dataset lists when support ends for 9,600 versions of 490 products, from programming languages and databases to phones.

Updated monthly. This copy is from 23 December 2026.

## What stands out

- **About 2,000 of the 9,600 versions are still supported.** For most of the rest, using them means going without free security fixes.
- **Support is often short.** The typical version gets 1.5 years, and more than a third get less than one. The list includes many products that bring out a new version every few weeks or months.
- **It depends on the product.** A Red Hat Enterprise Linux version typically gets 10 years, a Python version five, a Kubernetes version just over one and a Chrome version about a month.
- **iPhones have lasted longest among phones.** Of the models already out of support, iPhones typically got seven and a half years, Samsung phones just under four and Google's Pixels three. Samsung and Google now promise longer for newer models.

## Data

- `data/versions.csv`: one row per version, with its release date, the date support ends and the years between.
- `data/products.csv`: one row per product, with the typical length of support and a link to its page on endoflife.date. "Typical" is the median: half the versions got longer, half shorter.

Kinds of product: server software, applications, operating systems, devices, frameworks, databases, programming languages, online services and a couple of standards.

## Caveats

- **Volunteers keep these dates,** mostly from makers' announcements. Check the maker's own page before you act on one. The `page` column leads to the sources.
- **Future dates can change, and some are approximate.** Some makers give only a month, or a time counted from the day of sale, where the site gives a day. Python, Ruby, Ubuntu and Google's Pixel phones are examples.
- **Online services are in the list too,** and end differently. One in five of the dates in 2027 is for a service, such as a cloud database or an AI model. An AI model usually stops working when it is retired, and some of those dates are the earliest possible day, not a fixed one.
- **"Support ends" doesn't mean the same for every product.** It is usually the end of free security fixes, and `what_support_means` gives the site's own label. Many makers sell longer cover: `extended_support_ends` has the date where the site lists one. For Windows Server 2016 that is January 2030.
- **About 1,300 versions have no end date.** More than 40% of those have already lost support. Some makers, such as Apple, don't announce an end date in advance. Versions without one are missing from the typical figures.
- **The typical figures mix old and new versions.** PHP's is about three years, but new PHP versions now get four.
- **Don't read the counts as a trend.** A product with many small versions counts many times, and the list has grown over the years.
- **It isn't every product.** The site covers what its volunteers add.

## Source and licence

Source: [endoflife.date](https://endoflife.date/), from its [public API](https://endoflife.date/docs/api/v1/), retrieved 23 December 2026.

Licence: [MIT](https://github.com/endoflife-date/endoflife.date/blob/master/LICENSE), copyright endoflife.date contributors. A copy is in this repository. We worked out the years of support and the typical figures. endoflife.date hasn't endorsed this version. DataHub's own work is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/software-end-of-life/blob/main/.github/workflows/update.yml) downloads the full list on the 3rd of each month. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
