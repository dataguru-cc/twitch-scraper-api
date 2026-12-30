# Twitch Scraper API

Scrape Twitch with a JSON API. This repo has working Python examples for DataGuru's Twitch scraper APIs: Twitch Channel Profile, Twitch Game Category and Twitch Live Stream.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Twitch APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Twitch Channel Profile](#twitch-channel-profile) | Scrape Twitch streamer channel info, follower count, bio, social links, and broadcaster status. | $0.0006 | [https://dataguru.cc/apis/twitch-profile/](https://dataguru.cc/apis/twitch-profile/) |
| [Twitch Game Category](#twitch-game-category) | Scrape active streams, viewers, and channels for a Twitch game or category. | $0.0006 | [https://dataguru.cc/apis/twitch-category/](https://dataguru.cc/apis/twitch-category/) |
| [Twitch Live Stream](#twitch-live-stream) | Scrape live stream status, stream title, game/category, viewer count, and uptime on Twitch. | $0.0006 | [https://dataguru.cc/apis/twitch-stream/](https://dataguru.cc/apis/twitch-stream/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/twitch-scraper-api.git
cd twitch-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py twitch-profile
```

## Examples

Every example covers all 3 Twitch APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O twitch.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Twitch Channel Profile

Scrape Twitch streamer channel info, follower count, bio, social links, and broadcaster status.

- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/profile`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/twitch-profile/
- Documentation: https://dataguru.cc/documentation/twitch-profile/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | yes | Twitch channel username or URL, e.g. ninja |

**Response fields:** `id`, `username`, `name`, `profile_url`, `profile_photo`, `banner`, `bio`, `followers`, `following`, `is_partner`, `is_affiliate`, `is_live`, `stream`, `last_broadcast`, `last_broadcast_url`, `color_hex`, `counts`, `external_links`, `social_links`, `panels`, `videos`, `clips`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "ninja"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": "641972806",
  "username": "kaicenat",
  "name": "KaiCenat",
  "profile_url": "https://www.twitch.tv/kaicenat",
  "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/bf6a04cf-3f44-4986-8eed-5c36bfad542b-profile_image-300x300.png",
  "banner": "https://static-cdn.jtvnw.net/jtv_user_pictures/dc54e6bc-e0ae-44ea-8f58-d97744344d96-profile_banner-480.png",
  "bio": "KaiCenat streams live on Twitch! Check out their videos, sign up to chat, and join their community.",
  "followers": 22259261,
  "following": null,
  "is_partner": true,
  "is_affiliate": false,
  "is_live": false,
  "stream": null,
  "last_broadcast": {
    "id": "321870914400",
    "title": "MEETING THE AVENGERS ON STREAM",
    "game": "Just Chatting",
    "started_at": "2026-12-12T19:25:53.572525Z",
    "url": "https://www.twitch.tv/videos/2956741889",
    "is_mature": false
  },
  "last_broadcast_url": "https://www.twitch.tv/videos/2956741889",
  "color_hex": "FA2929",
  "counts": {
    "followers": 22259261,
    "following": null,
    "videos_posted": 214,
    "clips_posted": 20
  },
  "external_links": [
    "https://www.instagram.com/kaicenat/?hl=en",
    "https://twitter.com/KaiCenat",
    "https://www.youtube.com/c/KaiCenat",
    "https://youtube.com/@kaicenatlive?si=auACMqFfcaTcLJXl",
    "https://www.twitch.tv/products/imkaicenat"
  ],
  "social_links": [],
  "panels": [
    {
      "id": "96051642",
      "title": "SUBSCRIBE",
      "description": "Subcribe Now!",
      "link_url": "https://www.twitch.tv/products/imkaicenat",
      "image_url": "https://panels.twitch.tv/panel-641972806-image-1a190c54-35c4-4483-823b-2de32c95ac7f"
    },
    {
      "id": "95957523",
      "title": "TWITTER",
      "description": "Go Follow My Twitter!",
      "link_url": "https://twitter.com/KaiCenat",
      "image_url": "https://panels.twitch.tv/panel-641972806-image-0be15b03-3cba-4664-9dbb-5aecc9fcbe7a"
    },
    {
      "id": "95957200",
      "title": "INSTAGRAM",
      "description": "Go Follow Me On IG!",
      "link_url": "https://www.instagram.com/kaicenat/",
      "image_url": "https://panels.twitch.tv/panel-641972806-image-908b9e33-b6d5-4298-8e8c-9358317a0b06"
    }
  ],
  "videos": [
    {
      "id": "2956741889",
      "title": "MEETING THE AVENGERS ON STREAM",
      "url": "https://www.twitch.tv/videos/2956741889",
      "views": 2961464,
      "duration": 9871,
      "published_at": "2026-12-12T16:41:18Z",
      "thumbnail": "https://static-cdn.jtvnw.net/cf_vods/d2vi6trrdongqn/50c844e3b26585a77558_kaicenat_321870914400_1797093673//thumb/thumb0-320x180.jpg"
    },
    {
      "id": "2956017265",
      "title": "🍿 WATCHING EVERY MARVEL MOVIE ON STREAM NEXT: The Fantastic Four: First Steps (2025) 🍿",
      "url": "https://www.twitch.tv/videos/2956017265",
      "views": 3138134,
      "duration": 66819,
      "published_at": "2026-12-11T22:07:21Z",
      "thumbnail": "https://static-cdn.jtvnw.net/cf_vods/d2vi6trrdongqn/8979096eda7f7282eee1_kaicenat_321858428384_1797026836//thumb/thumb0-320x180.jpg"
    },
    {
      "id": "2955651728",
      "title": "🍿 WATCHING EVERY MARVEL MOVIE ON STREAM NEXT: Black Panther: Wakanda Forever (2022) 🍿",
      "url": "https://www.twitch.tv/videos/2955651728",
      "views": 2163805,
      "duration": 25870,
      "published_at": "2026-12-11T14:55:55Z",
      "thumbnail": "https://static-cdn.jtvnw.net/cf_vods/d2vi6trrdongqn/0aa801a7575d8ce790ca_kaicenat_321853908448_1797000950//thumb/thumb0-320x180.jpg"
    }
  ],
  "clips": [
    {
      "id": "3608873821",
      "title": "Kevin Hart gets drenched",
      "url": "https://www.twitch.tv/kaicenat/clip/FaintCrazyEyeballMcaT-NQXM-eo18gDGQSDh",
      "views": 2732936,
      "duration": 17,
      "created_at": "2024-06-11T10:50:17Z",
      "game": "Just Chatting",
      "thumbnail": "https://static-cdn.jtvnw.net/twitch-video-assets/twitch-vap-video-assets-prod-us-west-2/be6a850b-571d-4f5b-9875-8ffaa54dc22e/landscape/thumb/thumb-0000000000-1920x1080.jpg"
    },
    {
      "id": "574125272",
      "title": "TRAVIS SCOTT WANTS TO DO A 24 HOUR STREAM",
      "url": "https://www.twitch.tv/kaicenat/clip/InnocentAntediluvianCarabeefPanicBasket-6MfF_-tWB7yv0_CD",
      "views": 1478964,
      "duration": 29,
      "created_at": "2024-06-23T13:37:39Z",
      "game": "ELDEN RING",
      "thumbnail": "https://static-cdn.jtvnw.net/twitch-video-assets/twitch-vap-video-assets-prod-us-west-2/ad5b6cd7-b103-42dc-8de2-cc2364d839d8/landscape/thumb/thumb-0000000000-1920x1080.jpg"
    },
    {
      "id": "2904639113",
      "title": "TYLA FRIENDONE KAI",
      "url": "https://www.twitch.tv/kaicenat/clip/PeppyBelovedWrenchPMSTwin-d9QSnX_sIrzsJ_YQ",
      "views": 1456857,
      "duration": 58,
      "created_at": "2024-03-25T04:19:37Z",
      "game": "Just Chatting",
      "thumbnail": "https://static-cdn.jtvnw.net/twitch-video-assets/twitch-vap-video-assets-prod-us-west-2/5725ec94-abef-4301-87bb-c776a4366ccb/landscape/thumb/thumb-0000000000-1920x1080.jpg"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Channel Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Twitch Game Category

Scrape active streams, viewers, and channels for a Twitch game or category.

- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/category`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/twitch-category/
- Documentation: https://dataguru.cc/documentation/twitch-category/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category_slug` | string | yes | Game or category name/slug, e.g. counter-strike, just-chatting |

**Response fields:** `category`, `scraped_at`, `live_streams_count`, `total_viewers`, `streams`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/category" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_slug": "counter-strike"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "category": {
    "id": "32399",
    "name": "Counter-Strike",
    "slug": "counter-strike",
    "url": "https://www.twitch.tv/directory/category/counter-strike",
    "box_art": "https://static-cdn.jtvnw.net/ttv-boxart/32399-285x380.jpg",
    "description": "Counter-Strike has been the pioneering tactical shooter since the franchise debuted in November 2000. This legacy continues with CS2.\n"
  },
  "scraped_at": "2026-12-15T13:12:13.029224+00:00",
  "live_streams_count": 43,
  "total_viewers": 33158,
  "streams": [
    {
      "rank": 11,
      "stream_id": "317485171926",
      "title": "FACEIT PLACEMENT MATCHES DONE | GOING FOR RANK 1!!",
      "username": "f0rest",
      "broadcaster_name": "f0rest",
      "viewers": 878,
      "started_at": "2026-12-15T09:10:10Z",
      "language": "SV",
      "tags": [
        "Ranked",
        "Pro",
        "Beard",
        "Boomer",
        "Genius"
      ],
      "stream_url": "https://www.twitch.tv/f0rest",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_f0rest-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/d2e480bb-5c99-48ea-b6e2-5398042afcdc-profile_image-150x150.png"
    },
    {
      "rank": 18,
      "stream_id": "319777018742",
      "title": "🟢BRASIL NO TOPO NOVAMENTE🟢 ❗ g4❗nesha❗upgrader",
      "username": "y4s_",
      "broadcaster_name": "y4s_",
      "viewers": 591,
      "started_at": "2026-12-15T12:31:36Z",
      "language": "PT",
      "tags": [
        "Português",
        "y4s",
        "GamersClub",
        "csgo",
        "lobby"
      ],
      "stream_url": "https://www.twitch.tv/y4s_",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_y4s_-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/226fdf05-f090-46f9-9e54-85f60d094977-profile_image-150x150.png"
    },
    {
      "rank": 21,
      "stream_id": "317485909974",
      "title": "🟠 Возвращаем прайм 🟠new season 3500elo FACEIT🟠📍Delay 50sec 📍 !tg",
      "username": "frinncs",
      "broadcaster_name": "frinnCS",
      "viewers": 500,
      "started_at": "2026-12-15T11:36:36Z",
      "language": "RU",
      "tags": [
        "Русский",
        "English",
        "CS2",
        "faceit",
        "Esports"
      ],
      "stream_url": "https://www.twitch.tv/frinncs",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_frinncs-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/eca3914d-c677-49a8-9f05-0e79a6bedfb1-profile_image-150x150.png"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Game Category",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Twitch Live Stream

Scrape live stream status, stream title, game/category, viewer count, and uptime on Twitch.

- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/stream`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/twitch-stream/
- Documentation: https://dataguru.cc/documentation/twitch-stream/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | no | Twitch username or omit to browse top active streams |

**Response fields:** `is_live`, `username`, `name`, `message`, `stream`, `last_broadcast`, `broadcaster`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/stream" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "live_streams_tracked": 28,
  "total_viewers_tracked": 343382,
  "streams": [
    {
      "rank": 11,
      "username": "kamet0",
      "name": "Kamet0",
      "title": "DERNIER JOUR, TOUT SE JOUE MAINTENANT | RUSH MASTER SUR LOL EN DUO AVEC DOMINGO ! JOUR 5/5 (!dpm)",
      "game": "League of Legends",
      "viewers": 10510,
      "started_at": "2026-12-15T06:36:30Z",
      "language": "FR",
      "tags": [
        "Français",
        "LEC",
        "leagueoflegends",
        "esport",
        "VCT"
      ],
      "stream_url": "https://www.twitch.tv/kamet0",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_kamet0-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/dbca03f2-578c-454f-8fa8-a76b089164e4-profile_image-150x150.png",
      "followers": 2147135
    },
    {
      "rank": 26,
      "username": "haumpah",
      "name": "하음파_",
      "title": "Revenge Time🔥 (12/15) 復仇之刃 .. ! 🗡️🗡️",
      "game": "Just Chatting",
      "viewers": 4340,
      "started_at": "2026-12-15T11:43:43Z",
      "language": "KO",
      "tags": [
        "한국어",
        "中文",
        "korean",
        "Dance",
        "kpop"
      ],
      "stream_url": "https://www.twitch.tv/haumpah",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_haumpah-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/27f8da21-5138-41b1-b6fb-536d4ef38058-profile_image-150x150.png",
      "followers": 106057
    },
    {
      "rank": 28,
      "username": "dmitry_lixxx",
      "name": "Dmitry_Lixxx",
      "title": "100 000 ЖИТЕЛЕЙ | !tg !winline !ЯО",
      "game": "Cities: Skylines II",
      "viewers": 4096,
      "started_at": "2026-12-15T08:55:13Z",
      "language": "RU",
      "tags": [
        "Русский",
        "ESL",
        "major",
        "CS2",
        "IRL"
      ],
      "stream_url": "https://www.twitch.tv/dmitry_lixxx",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_dmitry_lixxx-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/a0926e97-e614-431c-ae1d-57d668656ea5-profile_image-150x150.png",
      "followers": 2000095
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Live Stream",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
