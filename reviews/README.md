# Reviews

One folder per version. Each folder has an `index.json` that lists the committed review export files:

```json
{ "version": "2.2.0", "files": ["review-2.2.0-jaden-20261201-0930.json"] }
```

Export files come from **Studio → Review Hub → Export My Review JSON**. The shape is in `review.schema.json`. Merging takes every comment (by id) and the newest decision per reviewer per screen.
