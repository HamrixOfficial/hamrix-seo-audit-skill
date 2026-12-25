# Source notes and validation checklist

Reviewed December 25, 2026. The guidance is an original synthesis of the official sources below, not a reproduction of their articles. Recheck documentation before applying to a changing platform.

| Area | Evidence and acceptance test | Primary source |
|---|---|---|
| Eligibility | Eligible pages respond successfully, are accessible to the intended crawler, and have indexable content. Confirm actual Google indexing through URL Inspection; public eligibility isn't proof. | [Google Search Essentials](https://developers.google.com/search/docs/essentials) |
| Discovery | Sitemap and internal links point to intended URLs; no mistaken staging pages or redirect URLs in priority sitemap samples. | [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) |
| Canonical and redirects | Preferred URL returns expected status/content; sitemap, canonical, links and redirect destination agree. Do not use noindex just to prefer a duplicate canonical. | [Canonicalization methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) |
| Robots and rendering | Inspect robots.txt, response headers, original and rendered markup. A blocked crawler may not see a noindex tag; do not infer index state from robots.txt. JS links must be discoverable and key metadata stable. | [Crawling and indexing](https://developers.google.com/search/docs/crawling-indexing), [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) |
| Localization | Validate target status and locale, reciprocal alternate relationships and canonical preference. Confirm content is actually localized, not only a place-name swap. | [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) |
| Structured data | Parse JSON-LD; compare claims with visible page, validate eligible types using appropriate tools; no promise of rich results. | [Structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) |
| Experience | Compare 75th percentile field LCP/INP/CLS by device with current thresholds; label insufficient field data; lab data diagnoses rather than proves population experience. | [Web Vitals](https://web.dev/articles/vitals), [LCP](https://web.dev/articles/lcp) |
| Search performance | Capture complete period, source property, search type, page/country/query/device filters and aggregation mode. A blank or suppressed query is not zero, and average position is not a fixed rank. | [Performance report data](https://support.google.com/webmasters/answer/17011364), [Metrics definitions](https://support.google.com/webmasters/answer/7042828) |
| Generative AI | Search fundamentals and original useful content; use available AI-specific reporting explicitly, avoid double-counting overlapping datasets and don't promise citation. | [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Search Console generative AI insights](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) |
| Abuse prevention | No scaled thin pages, manufactured reviews, purchased ranking links or misleading claims. | [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies) |

## Sample issue

**EXAMPLE-001 (synthetic):** `https://example.com/uk/services` returns 200, but rendered canonical targets the distinct `/us/services` page. Both are intended market variants. **Impact:** conflicting signals and mismatched buyer experience. **Confidence:** high for the observed markup, unknown for ranking impact. **Fix:** align preferred regional canonical and reciprocal locale links with intended regional content. **Acceptance:** verify both final URLs, original/rendered canonical, hreflang return links and correct CTA destination; recheck Search Console once reprocessed.

## Measurement rules

- Use a stable complete comparison period, tag migrations and algorithm/reporting changes, and call out attribution uncertainty.
- Inspect site-scope aggregated totals independently from breakdowns by URL, appearance or query. Compare like with like; never sum incompatible or overlapping reports.
- For sales pages, distinguish visits, clicks, accepted enquiry submissions, qualified enquiries, proposals and paid invoices. Do not interpret one metric as another.
