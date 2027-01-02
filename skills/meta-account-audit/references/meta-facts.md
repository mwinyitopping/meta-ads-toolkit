# Meta Ads facts, checked December 2026

Every line here was read on a Meta page on 22 or 23 December 2026. Meta changes these pages without notice. If a decision depends on a line and today is more than 60 days after that date, open the link and check again.

Labels used in this toolkit:

- **[Meta]**: stated on a Meta page linked here.
- **[House]**: a working rule. Never present it as a Meta rule.

## 1. Dated changes

| When | Change | What to do | Source |
|-|-|-|-|
| 21 January 2027 | Graph API v21.0 is removed | Check reporting tools and connectors that call the API | [v27 post](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/) |
| About February 2027, exact date to be confirmed | New eligible Sales ad sets made through any API version that target specific devices or operating systems also reach people on other mobile devices, unless the setting is turned off. In v27.0 since 4 November 2026. Existing ad sets do not change. Not available for the Mobile App conversion location or Special Ad Categories | If the product only works on some devices, set `device` to 0 in tools that create ads through the API | [v27 post](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/) |
| About February 2027, exact date to be confirmed | Every API version refuses a location inside a lookalike audience. Lookalikes deliver to the locations of the ad set | Set the country in the ad set. Existing lookalikes keep running | [v27 post](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/) |
| 23 February 2027 | Marketing API v25.0 expires | Same check as above | [Version history](https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/versions) |
| 20 May 2027 | Graph API v22.0 is removed | Same check as above | [v27 post](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/) |

Already in force:

- Advantage+ shopping campaigns and Advantage+ app campaigns can no longer be created, copied or edited in their old form through the API (all versions since 19 May 2026). Advantage+ is now a state that Sales, App promotion and Leads campaigns can be in. [v25.0](https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version25.0)
- The existing customer budget cap is not available for new Advantage+ campaigns. Meta's way to copy it: one campaign with the budget set at campaign level, and two ad sets. One is limited to your customer list and has a maximum spend. The other excludes that list. Make sure the customer list is a limit, not a suggestion. [Advantage+ campaigns](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns), checked 2 January 2027
- 7-day view and 28-day view results are no longer returned by the Insights API since 12 January 2026. [2025 changes](https://developers.facebook.com/documentation/ads-commerce/marketing-api/out-of-cycle-changes/occ-2025)
- US market reports use Comscore Markets instead of Nielsen DMAs since 22 June 2026. [2026 changes](https://developers.facebook.com/documentation/ads-commerce/marketing-api/out-of-cycle-changes/occ-2026)
- Age and gender can be set on the creative instead of the ad set (creative audience pairing), in the API since 19 October 2026. [2026 changes](https://developers.facebook.com/documentation/ads-commerce/marketing-api/out-of-cycle-changes/occ-2026)
- From API v27.0, Meta may turn on Product showcase, which adds catalog products to an ad, when it is confident that a product set matches. It can be turned off. [v27 post](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/)
- Poll ads and the Messenger Stories placement are gone, and v26.0 removed the Instagram Explore feed placement. [v26.0](https://developers.facebook.com/documentation/ads-commerce/marketing-api/marketing-api-changelog/version26.0)
- Ads about social issues, elections or politics are not allowed in the European Union since 6 October 2025. [2025 changes](https://developers.facebook.com/documentation/ads-commerce/marketing-api/out-of-cycle-changes/occ-2025)

## 2. Learning phase

- An ad set usually leaves the learning phase after about 50 results in the week after its last significant edit. Results are less stable and cost per result is usually higher during it. [Learning phase](https://www.facebook.com/business/help/112167992830700)
- Shops ads need at least 17 website purchases and 5 purchases on Meta instead. [Learning phase](https://www.facebook.com/business/help/112167992830700)
- **Learning limited** means the ad set is unlikely to reach about 50. Meta says it is not a penalty but a sign that the budget is not being spent effectively. Its fixes: combine ad sets, widen the audience, raise the budget, raise the bid or cost goal, or choose a more frequent event. [Learning limited](https://www.facebook.com/business/help/269269737396981)
- Always restarts learning: a change to targeting, creative, optimization event or bid strategy, a new ad in the ad set, or a pause of 7 days or longer. [Significant edits](https://www.facebook.com/business/help/316478108955072)
- May restart it, depending on size: budget, ad set spending limit, and the amount of a bid control, cost goal or ROAS goal. Meta's only examples are $100 to $101 (unlikely) and $100 to $1,000 (may). **Meta gives no percentage.** The common "20% rule" is not on that page. [Significant edits](https://www.facebook.com/business/help/316478108955072)
- Adding an ad set to a campaign with a campaign budget does not restart the others. [Significant edits](https://www.facebook.com/business/help/316478108955072)

## 3. Budgets

- **Daily budget**: up to 175% of it on one day, and never more than 7 times it in a week from Sunday to Saturday. With ad set budget sharing on, up to 210% in a day and 840% in a week. [Daily budgets](https://www.facebook.com/business/help/190490051321426)
- After a mid-week change, spend is prorated for the rest of the week, plus up to 25% of the daily budget. [Daily budgets](https://www.facebook.com/business/help/190490051321426)
- **How big?** Meta's pages give two rules for two cases. In general, at least 10 times the average cost of the result. With a cost per result goal, at least 5 times the goal. [Performance goals](https://www.facebook.com/business/help/355670007911605), [Minimum budgets](https://www.facebook.com/business/help/203183363050448)
- Neither reaches 50 results a week. That takes about 7.1 times the cost per result a day (50 / 7).
- **Campaign budget** (also called Advantage+ campaign budget) moves money between ad sets and may give most of it to one. Meta says to judge results at campaign level, not per ad set. It suits campaigns with 2 or more ad sets. [About](https://www.facebook.com/business/help/153514848493595)
- With a campaign budget, Meta advises against pausing ad sets because delivery is low, against more than 70 ad sets, and against much use of ad set spend limits. [Best practices](https://www.facebook.com/business/help/2177212182495139)
- Ad set budgets are the choice when each ad set needs a fixed amount. With several ad sets they turn Advantage+ off. [Budget strategy](https://www.facebook.com/business/help/1602924913861363)
- A lowered lifetime budget must be at least what is already spent plus 10% of the last 2 days' spend. [Minimum budgets](https://www.facebook.com/business/help/203183363050448)

## 4. Bid strategies

| Strategy | What it does | Meta's advice |
|-|-|-|
| Highest volume | Most results for the full budget. No cost promise | Choose it when spending the full budget matters most |
| Highest value | Most purchase value for the full budget | Run it for at least 2 weeks to find a ROAS to start from |
| Cost per result goal | Aims for an average cost. May underspend | Works best at 50 to 100 or more results a week per ad set. Judge weekly averages. Wait 7 days after a change |
| ROAS goal | Aims for an average return. May underspend | Same 50 to 100 a week. Start 10 to 20% below your average ROAS. Run 3 weeks before scaling. Move the goal by 5 to 10% at a time |
| Bid cap | The most Meta may bid in one auction. It is not the cost you see in reports | For cost control, Meta points to cost per result goal |

Sources: [Cost per result goal](https://www.facebook.com/business/help/272336376749096), [ROAS goal](https://www.facebook.com/business/help/288309751798466), [Bid cap](https://www.facebook.com/business/help/586282251886816)

- A ROAS goal of 1.00 is what Meta calls break even, because it compares ad spend with sales, not with profit. Real break-even ROAS is 1 divided by the margin before ads. [ROAS goal](https://www.facebook.com/business/help/288309751798466)
- **Maximize value of conversions** on a website needs an event with a value and currency. Meta recommends at least 100 events with 5 different values in 14 days. Apps need 15 in-app purchases with values in 7 days. [Requirements](https://www.facebook.com/business/help/571188993373447)

## 5. Advantage+ campaigns

- Sales, App promotion and Leads campaigns start in the Advantage+ setup. It needs all three: campaign budget, Advantage+ audience and Advantage+ placements. Narrow one too far and the section shows Advantage+ off. Manual options stay available. [What turns it off](https://www.facebook.com/business/help/906206294602874), [API guide](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns)
- Limits set at ad account level, such as a minimum age or countries you do not ship to, do not turn it off. Nor does raising the minimum age up to 25, or excluding a custom audience, in the ad set. [What turns it off](https://www.facebook.com/business/help/906206294602874)
- Meta's published gains are Meta's own data. Never promise them:
  - Leads campaigns with Advantage+ on: 14% lower cost per lead and 10% lower cost per qualified lead on average, in early testing. [Leads](https://www.facebook.com/business/help/992035952809423)
  - Advantage+ audience: 14.8% lower cost per result for Awareness, 9.7% for Traffic, Engagement and Leads, 7.2% for Sales and App promotion. [Audience](https://www.facebook.com/business/help/273363992030035)
- **Opportunity score** does not reflect actual or future performance. Meta says so itself. [Campaign budget](https://www.facebook.com/business/help/153514848493595)

- **Things Meta can change without asking you again.** Decide each one on purpose:
  - Automated rules can raise budgets, change bids and pause ads by themselves. Meta says to keep watching anyway. For budgets, choose the notification only. [Automated rules](https://www.facebook.com/business/help/1694779440789213)
  - A campaign budget moves money between ad sets. The total does not change. [Campaign budget](https://www.facebook.com/business/help/153514848493595)
  - Some creative enhancements, and Product showcase, may be on by default (sections 1 and 7).
  - Opportunity score recommendations need someone to apply them. We found no Meta page that describes them applying themselves. [Recommendations](https://developers.facebook.com/documentation/ads-commerce/marketing-api/overview/performance-recommendations)

## 6. Audiences

- In Advantage+ audience, **controls** are limits: location, minimum age, languages, excluded custom audiences. **Suggestions** are hints: custom and lookalike audiences, age, gender, detailed targeting. Ads can reach people outside a suggestion. [Audience settings](https://www.facebook.com/business/help/25941857932125812)
- To make a suggestion a limit, choose "Further limit the reach of your ads" and clear "Use as a suggestion". [Create](https://www.facebook.com/business/help/793748385630490)
- Advantage+ audience is **not recommended for retargeting**. [About](https://www.facebook.com/business/help/273363992030035)
- Lookalike audiences cannot be excluded in Advantage+ audience. [Create](https://www.facebook.com/business/help/793748385630490)
- For a city or region, "Reach more people likely to respond to your ads" can be on by default. It adds people elsewhere in the country who showed interest in the place. Turn it off if you can only serve people there. [Location](https://www.facebook.com/business/help/726389026372510)
- Up to 500 custom audiences per ad account. [Custom audiences](https://www.facebook.com/business/help/744354708981227)
- Two of your ads never bid against each other. Meta enters the one with the highest total value. The harm of overlap is that the other ad set may not spend or learn. [Auction overlap](https://www.facebook.com/business/help/537699989762051)
- Ads that include people under 18 lose gender, detailed targeting, custom and lookalike audiences, cost per result goal and more. In the EU, EEA and Switzerland ads do not deliver to under 18s at all. [Teens](https://www.facebook.com/business/help/229435355723442)

## 7. Creative

- Recommended text lengths for most placements: primary text 125 characters, headline 40, description 25. Longer text may be cut off. These are not hard limits. [Text](https://www.facebook.com/business/help/223409425500940)
- Shapes to supply: 4:5 for Facebook Feed, and 9:16 for Stories and Reels. The page's table and its text disagree for Instagram Feed and a few others, so check the Ads Guide for the exact placement. [Aspect ratios](https://www.facebook.com/business/help/682655495435254)
- Facebook Feed image: 4:5, 1440 x 1800 pixels, JPG or PNG, 30 MB. The awareness page suggests 50 to 150 characters of primary text and a 27 character headline, shorter than the general figure above. [Ads Guide](https://www.facebook.com/business/ads-guide/update/image/facebook-feed), checked 2 January 2027
- Instagram Reels video ad: 9:16, 1440 x 2560 pixels, MP4 or MOV, up to 15 minutes and 4 GB, no licensed music. Suggested primary text: 44 characters. Keep words and logos out of the top 14%, the bottom 35% and 6% on each side. [Ads Guide](https://www.facebook.com/business/ads-guide/update/video/instagram-reels), checked 2 January 2027
- **Creative fatigue** is measured on cost per result against your own past ads. "Creative limited": higher, but less than double. "Creative fatigue": double or more. Meta suggests a materially different new ad, and says keeping the old one on may give the best results. The status does not cover ad sets with several creatives, catalog ads or dynamic creative. [Creative fatigue](https://www.facebook.com/business/help/1346816142327858)
- Too many ads at once means fewer leave the learning phase. Ads running or in review per Page: 250 if the best month so far was under $100,000, then 1,000 (under $1 million), 5,000 (under $10 million) and 20,000. [Ad volume](https://www.facebook.com/business/help/2720085414702598), [Limits](https://www.facebook.com/business/help/766697140509126)
- One ad can hold up to 10 images and videos. [Ad volume](https://www.facebook.com/business/help/2720085414702598)
- Some Advantage+ creative enhancements are on by default. They can change text, add music, generate backgrounds or show comments. Review them per ad, above all in regulated industries. [Advantage+ creative](https://www.facebook.com/business/help/297506218282224), [Text](https://www.facebook.com/business/help/223409425500940)

## 8. Tracking and attribution

- Send the same website events through the Meta Pixel and the Conversions API, and remove duplicates. Aim for at least 75% of pixel events to arrive by the API too. [Best practices](https://www.facebook.com/business/help/308855623839366)
- Two copies count once when `event_name` and `event_id` match. The name plus `external_id` or `fbp` can also work. [Deduplication](https://www.facebook.com/business/help/823677331451951)
- The two copies must reach Meta within 48 hours of the first one, so send the server copy straight away. Two copies from the same source, such as two pixel events, are not merged. [Duplicate events](https://developers.facebook.com/documentation/ads-commerce/conversions-api/deduplicate-pixel-and-server-events), checked 2 January 2027
- Event match quality is a score from 0 to 10 over the last 48 hours, for website events sent by the API. Email and click ID have high priority. Meta's page gives no pass mark. [Event match quality](https://www.facebook.com/business/help/765081237991954)
- Send web events within 1 hour for Sales and Leads ads. The limit is 7 days, or 24 hours for catalog ads. Offline events count for attribution up to 62 days late. [Delay times](https://www.facebook.com/business/help/801591810609156)
- **Attribution models**: standard, incremental, and custom from an outside tool. The model changes delivery as well as reporting. Do not compare results between ad sets with different models in the overview table. Use Compare Attribution Settings. [Attribution](https://www.facebook.com/business/help/460276478298895)
- **Standard settings**: click-through (1 or 7 days, link clicks only), engage-through (1 day, other clicks, or a video played for 5 seconds), and view-through (1 day). Some accounts still have the older versions. [Attribution](https://www.facebook.com/business/help/460276478298895)
- "Website and shop" with Maximize value supports only the Purchase event and click-through. [Goals](https://www.facebook.com/business/help/416997652473726)

## 9. Leads

- Leads campaigns can ask for **Maximize number of leads** or **Maximize number of qualified leads**. Qualified leads is listed for website, instant forms, and either one combined with calls or each other. [Goals](https://www.facebook.com/business/help/416997652473726)
- To optimize for a CRM stage from instant forms, Meta asks for: at least 200 leads a month, uploads at least daily, a stage reached within 28 days of the lead, and a rate from lead to that stage between 1% and 40%. [CRM guide](https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration)
- Store Meta's 15 to 17 digit lead ID in the CRM. Send every stage, including the raw lead, at least 2 stages and preferably 3. Do not change the pixel later, because that restarts training. [CRM guide](https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration), [FAQ](https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/faq)
- Meta gives two training times: 2 to 4 weeks in the guide, 1 to 2 months in the FAQ. Plan for the longer one. Same two pages.
- **Form types**: More volume (default), Higher intent (adds a review step) and Rich creative (brand colours, images, more text). Higher intent forms show only in the Facebook and Instagram feeds on mobile. [Form types](https://www.facebook.com/business/help/252352181957512)
- **Phone verification** sends a one-time code by SMS or WhatsApp before the form can be sent. Landlines cannot pass. A verified number is not asked again for 180 days. Not available to businesses based in Iraq, Morocco, Nigeria, Pakistan, Sri Lanka or Uzbekistan. [Verification](https://www.facebook.com/business/help/898260175547909)

## 10. Policy

- **Special Ad Categories**: housing, employment, financial products and services, and social issues, elections or politics. The first three limit the audience: age is fixed at 18 to 65+ and all genders, lookalikes are removed, and location and detailed targeting are restricted. [Special Ad Categories](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category)
- The financial category is required for advertisers based in the United States or showing ads there, since 14 January 2025. Ads may be rejected without it. Credit ads also need it in Canada and parts of Europe. [Special Ad Categories](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category)
- Financial advertisers must verify their identity, and show authorization where a regulator requires it. Loans of 90 days or less, payday loans, binary options and contracts for difference cannot be advertised. In the United States, investment products need a verified broker or adviser. [Financial services](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/financial-services/)
- Review usually finishes within 24 hours, can take longer, and covers the landing page. Ads can be reviewed again after they go live. [Ad Standards](https://transparency.meta.com/policies/ad-standards/)
- **Personal attributes**: an ad may not say or imply that you know the reader's race, religion, age, sexual orientation, gender identity, disability, health, vulnerable financial status, criminal record, union membership, voting status or name. "You" is fine without such an attribute. Meta's examples: "A service for teens" is allowed, "Are you 18 years old?" is not. [Personal attributes](https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/)
- **Health, weight loss, supplements and cosmetic procedures**: target 18 and over. No negative statements about someone's appearance, no close-ups of pinched fat, no claim to cure an incurable disease such as diabetes, cancer or psoriasis. Claims about managing symptoms are not covered by that ban. Before and after images of cosmetic procedures are allowed for 18 and over. Fitness services, general food, make-up and teeth whitening are outside the age rule. Prescription weight loss products follow the separate drugs policy. [Health and wellness](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/), changed 22 July 2026
- **Data you may not send to Meta** through the pixel, the Conversions API, audiences or URLs: health information, financial information such as income, credit or loan decisions, and other sensitive data. This includes the **names** of events, conversions and audiences, so "diabetes_quiz_done" breaks the rule by its name. [Prohibited information](https://www.facebook.com/business/help/361948878201809)
- **Data source categories**: Meta may label a website or app as health and wellness, financial service, politics, religion and others. Some labels bring extra limits on data. When Meta asks, you have 60 days to confirm, and after that Meta applies the limits of whichever category has the most events in the dataset, until you confirm. Check it in Events Manager. [Categories](https://www.facebook.com/business/help/1402913027039332)
- **Core setup** stops custom parameters and everything after the domain in a URL from being sent. Meta says it does not replace your own compliance. [Prohibited information](https://www.facebook.com/business/help/361948878201809)

## 11. Catalogs

- "Advantage+ catalog ads" are now called ads showing product media. Help pages use both names. [Required events](https://www.facebook.com/business/help/606577526529702)
- The pixel must send ViewContent, AddToCart and Purchase, each with `content_ids` or `contents`. [Required events](https://www.facebook.com/business/help/606577526529702)
- The product ID in the event must match the catalog `id` exactly. When `content_type` is `product_group`, send the group ID. [FAQ](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-catalog-ads/faq)
- **Catalog match rate**: aim above 75%, ideally above 90%. [Product recommendations](https://www.facebook.com/business/help/120193522268735)
- Provide `id`, `title`, `description`, `availability`, `condition`, `price`, `link`, `image_link` and `brand`. Each ad item needs at least one of `gtin`, `mpn` or `brand`, or `identifier_exists` set to `no`. One currency per feed. Price looks like `7.99 USD`. [Catalog fields](https://developers.facebook.com/documentation/ads-commerce/catalog/reference)
- A `sale_price` without `sale_price_effective_date` stays on until you remove it. [Catalog fields](https://developers.facebook.com/documentation/ads-commerce/catalog/reference)
- Items marked out of stock stop serving. A new image needs a new URL. Images: JPEG or PNG, up to 8 MB, at least 500 x 500, no promo text on them. [FAQ](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-catalog-ads/faq), [Images](https://www.facebook.com/business/help/686259348512056)
- Meta recommends the largest product set possible, usually All products, and optimizing for purchase. A curated set can still show other products when that option is on. Turn it off if you must promote only the set. [Product recommendations](https://www.facebook.com/business/help/120193522268735)
- Google Merchant Center feeds can be uploaded. Remove Google tracking from the `link` column first. [FAQ](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-catalog-ads/faq)

## 12. App promotion

- **Goals**: app installs, link clicks, app events, or value of conversions. Value works only with the Purchase event and lowest cost bidding. [App goals](https://www.facebook.com/business/help/675259936395308)
- With Advantage+ on you choose country, language and operating system. Gender, interests, included custom audiences and lookalikes are not available. Exclusions sit in the account's app settings. [App campaigns](https://www.facebook.com/business/help/309994246788275)
- Meta suggests lowest cost without a bid cap, many creatives refreshed a few times a month, no changes during learning, and no two campaigns to the same audience at once. Up to 50 images or videos can be added at a time. [Best practices](https://www.facebook.com/business/help/711378409718185)
- **iPhone (iOS 14 and later) with SKAdNetwork**: 9 campaigns per app, over up to 9 ad accounts, and 5 ad sets each. The attribution choice is Meta's Aggregated Event Measurement or Apple's SKAdNetwork. Do not add up installs or purchases across the two. [SKAdNetwork](https://developers.facebook.com/documentation/app-ads/SKAdNetwork-aem-and-limitations)

## 13. Messages

- Ads can open Messenger, Instagram or WhatsApp. With two or more chosen, Meta sends each person to the one where they are most likely to respond. [Click to message](https://www.facebook.com/business/ads/click-to-message-ads)
- **Goals differ by objective**: conversations or leads through messaging under Engagement and Leads, purchases through messaging under Sales. "Leads through messaging" is still being rolled out in Engagement. [Goals](https://www.facebook.com/business/help/416997652473726)
- **Purchases through messaging** needs purchase events sent to Meta: at least 5 in 30 days, by a messaging partner or by creating an order in the chat and marking it paid. The page describes this for Messenger. [Purchases](https://www.facebook.com/business/ads/click-to-message-ads/purchases-through-messaging)
- Say in the ad that a click opens a chat, and set a greeting or an automatic reply. [Click to message](https://www.facebook.com/business/ads/click-to-message-ads)

## 14. Stores

- **Omnichannel ads** are a Sales campaign that optimizes for purchases on the website and in stores together. Purchase is the only event. Attribution is 7-day click and 1-day view. [Omnichannel ads](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/omnichannel-ads)
- They need store purchases sent to Meta as offline events (`action_source` = `physical_store`) with value, currency and customer details. [Offline events](https://developers.facebook.com/documentation/ads-commerce/conversions-api/offline-events)
- Send them daily or faster. Data older than 3 days counts as stale. Meta scores this from 0 to 10 (offline data quality) and calls 8.5 or higher ready for omnichannel ads. Never send website sales as store sales. [Setup guide](https://developers.facebook.com/documentation/ads-commerce/marketing-api/best-practices/omni-optimal-setup-guide)
- Meta's pages disagree on how late a store sale may arrive: 7 days on the offline events page, 62 days on the delay times page. Plan for 7. [Offline events](https://developers.facebook.com/documentation/ads-commerce/conversions-api/offline-events), [Delay times](https://www.facebook.com/business/help/801591810609156)
- **Store sets** target a radius around your stores, automatic or fixed, in one country. They need store Pages with locations and opening hours. In Awareness, turn on Store locations. The old Store traffic objective is gone. [Store sets](https://www.facebook.com/business/help/628699626139328), [Objectives](https://www.facebook.com/business/help/1438417719786914)

## 15. Tests

- **A/B test**: splits people evenly, so nobody sees both versions. 1 to 30 days, and Meta advises at least 7. Longer if customers take longer to buy. Same budget on both sides, one variable, and no other campaign to the same audience. Turning ads on and off by hand is not a test. [About](https://www.facebook.com/business/help/1738164643098669), [Best practices](https://www.facebook.com/business/help/290009911394576)
- **Meta calls an A/B winner at 65% confidence or higher.** For lift tests it uses 90%. A winner at 65% is weak evidence. [Confidence](https://www.facebook.com/business/help/239549606692303)
- Meta suggests an estimated power of 80% or more before you start. [Confidence](https://www.facebook.com/business/help/239549606692303)
- **Conversion lift** keeps ads from a random holdout group, and the difference is what the ads caused. Meta suggests starting with one test over the whole account. Some tests show a minimum spend. [Experiments](https://www.facebook.com/business/help/2420136524735942)
- Meta's developer page says Conversion Lift is currently limited and to ask your Meta representative. The help page does not mention that. Look in Experiments to see if you have it. [Lift study](https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lift-studies)

## 16. Awareness and video

- **Awareness goals**: reach, impressions, ad recall lift, ThruPlay, or 2-second continuous views. Video views also sit under Engagement, with the ad as the conversion location. Traffic, Leads, App promotion and Sales do not optimize for views. [Objectives](https://www.facebook.com/business/help/1438417719786914), [Video views](https://www.facebook.com/business/help/1635030749917644)
- **ThruPlay** counts a video played to the end or for at least 15 seconds. [ThruPlay](https://www.facebook.com/business/help/471190536725647)
- **Ad recall lift** in reports is Meta's estimate, marked as in development. Compare it only between campaigns that run at the same time to the same kind of audience. A brand lift test measures it properly. [Ad recall lift](https://www.facebook.com/business/help/1029827880390718)
