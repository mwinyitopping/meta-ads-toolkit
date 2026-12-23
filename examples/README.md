# Sample data and answers

Two made-up companies. [make_examples.py](make_examples.py) made every number, with problems planted on purpose. Try a skill here first and check its answer against this page.

## B2C: Example Skin, an online skincare shop

62 USD an order, 60% margin. A purchase can cost 37.20 USD at most.

| File | Ask | What a good answer finds |
|-|-|-|
| `b2c/report.csv` | Audit this account. Our agency wants to move the money to retargeting. | Do not move it. Broad is about at break-even, interests are clearly over it, and the traffic campaign bought clicks that cannot be compared with sales. |
| `b2c/feed.csv`, `b2c/pixel_ids.txt` | Why do our product ads show the wrong items? | The pixel often sends the group ID while the catalog uses the ID of each size, so 56% match. Three prices are written wrongly, one ID is used twice, and three sale prices are above the normal price. |

## B2B: Example Freight, software that checks freight invoices

A customer brings 9,000 USD at 70% margin, so 6,300 USD before ads.

| File | Ask | What a good answer finds |
|-|-|-|
| `b2b/leads.csv` | Forms give us leads at 20 USD and the website at 100. Move everything to forms? | No. A customer cost 4,500 USD from forms and 1,500 from the website. With only 2 and 6 customers that gap is a strong hint, not proof. Qualified leads point the same way: 333 against 250. |
| `b2b/ads.csv` | Check these ads. | Draft 1 implies that the reader is broke, and claims a guarantee it cannot prove. Draft 2 is fine on length and wording. |
