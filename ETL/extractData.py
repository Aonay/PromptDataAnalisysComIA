from google_play_scraper import reviews
import pandas as pd


result, continuation_token = reviews(
  'com.bradesco',
  lang='pt',
  country='br',
  count=1000
)

print(result[0])

df = pd.DataFrame(result)

df.to_csv(
  "pr_bradesco_ps.csv",
  index=False,
  encoding="utf-8-sig"
)