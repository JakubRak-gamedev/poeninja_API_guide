# Path of Exile API Testing - poe.ninja API Documentation

A comprehensive guide for developers working with the **poe.ninja API** to access Path of Exile economy data.

## Table of Contents

- [Overview](#overview)
- [Quick Start](#quick-start)
- [API Endpoints](#api-endpoints)
- [Leagues](#leagues)
- [Item Types](#item-types)
- [Currency Types](#currency-types)
- [Response Format](#response-format)
- [Usage Examples](#usage-examples)
- [Important Notes](#important-notes)
- [Rate Limiting](#rate-limiting)
- [Error Handling](#error-handling)

---

## Overview

**poe.ninja** is a community-maintained service that provides Path of Exile economy data through a public REST API. It aggregates data from the official Path of Exile trade API and presents it in an easy-to-use format.

### Key Features

- ✅ **No Authentication Required** - All endpoints are public
- ✅ **Free to Use** - No API keys or registration needed
- ✅ **Real-time Data** - Updated frequently with current market prices
- ✅ **Multiple Data Types** - Currencies, items, maps, gems, and more
- ✅ **Multiple Leagues** - Supports Standard, Hardcore, and challenge leagues

### Base URL

```
https://poe.ninja/api/data
```

---

## Quick Start

### Installation

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### Basic Example

```python
import requests

url = "https://poe.ninja/api/data/currencyoverview"
params = {
    "league": "Keepers",
    "type": "Currency",
    "language": "en"
}

response = requests.get(url, params=params)
data = response.json()

for currency in data.get("lines", [])[:5]:
    print(f"{currency['currencyTypeName']}: {currency['chaosEquivalent']} chaos")
```

---

## API Endpoints

### 1. Currency Overview

Get currency exchange rates and fragment prices.

**Endpoint:**
```
GET /currencyoverview
```

**Parameters:**
- `league` (required) - League name (e.g., "Keepers", "Standard", "Hardcore")
- `type` (required) - Either `"Currency"` or `"Fragment"`
- `language` (optional) - Language code (default: `"en"`)

**Example:**
```python
url = "https://poe.ninja/api/data/currencyoverview"
params = {
    "league": "Keepers",
    "type": "Currency",
    "language": "en"
}
response = requests.get(url, params=params)
```

**Response Fields:**
- `currencyTypeName` - Name of the currency
- `chaosEquivalent` - Value in chaos orbs
- `detailsId` - Unique identifier
- `pay` / `receive` - Trade data
- `sparkLine` - Price trend data

---

### 2. Item Overview

Get prices and data for various item types.

**Endpoint:**
```
GET /itemoverview
```

**Parameters:**
- `league` (required) - League name
- `type` (required) - Item type (see [Item Types](#item-types) below)
- `language` (optional) - Language code (default: `"en"`)

**Example:**
```python
url = "https://poe.ninja/api/data/itemoverview"
params = {
    "league": "Keepers",
    "type": "UniqueWeapon",
    "language": "en"
}
response = requests.get(url, params=params)
```

**Response Fields:**
- `name` - Item name
- `chaosValue` - Value in chaos orbs
- `exaltedValue` - Value in exalted orbs
- `divineValue` - Value in divine orbs
- `count` - Number of listings
- `listingCount` - Total listings
- `icon` - Item icon URL
- `baseType` - Base item type
- `detailsId` - Unique identifier

---

## Leagues

### Current League

- **Keepers** - Current challenge league (Keepers of the Flame)
  - Started: October 31, 2025
  - Version: 3.27.0

### Common Leagues

| League Name | Description | Status |
|------------|-------------|--------|
| `Standard` | Permanent league | Always available |
| `Hardcore` | Permanent hardcore league | Always available |
| `Keepers` | Current challenge league | Active |
| `Keepers Hardcore` | Hardcore version of current league | Active |

### Important Notes About League Names

⚠️ **League names are case-sensitive and may differ from their display names!**

- "Keepers of the Flame" → Use `"Keepers"` in API
- "Affliction" → Use `"Affliction"` in API
- Always use the shortened version, not the full expansion title

### Finding the Correct League Name

The test script includes a function to test league name variations:

```python
# Test different variations to find the working one
working_league = test_league_variations("Keepers of the Flame")
# Returns: "Keepers"
```

---

## Item Types

The following item types are available for the `itemoverview` endpoint:

| Type | Description |
|------|-------------|
| `UniqueWeapon` | Unique weapons |
| `UniqueArmour` | Unique armor pieces |
| `UniqueAccessory` | Unique rings, amulets, belts |
| `UniqueFlask` | Unique flasks |
| `UniqueJewel` | Unique jewels |
| `UniqueRelic` | Unique relics |
| `UniqueMap` | Unique maps |
| `SkillGem` | Skill and support gems |
| `ClusterJewel` | Cluster jewels |
| `Map` | Regular maps |
| `BlightedMap` | Blighted maps |
| `BlightRavagedMap` | Blight-ravaged maps |
| `Oil` | Oils |
| `Incubator` | Incubators |
| `Scarab` | Scarabs |
| `Fossil` | Fossils |
| `Resonator` | Resonators |
| `Essence` | Essences |
| `DivinationCard` | Divination cards |
| `Prophecy` | Prophecies |
| `Beast` | Beasts |
| `BaseType` | Base item types |
| `HelmetEnchant` | Helmet enchantments |
| `DeliriumOrb` | Delirium orbs |
| `Invitation` | Invitations |
| `Artifact` | Artifacts |
| `Memory` | Memories |

---

## Currency Types

For the `currencyoverview` endpoint, use one of these types:

| Type | Description |
|------|-------------|
| `Currency` | Standard currencies (Chaos Orb, Divine Orb, etc.) |
| `Fragment` | Currency fragments (Breachstones, fragments, etc.) |

---

## Response Format

### Currency Overview Response

```json
{
  "lines": [
    {
      "currencyTypeName": "Exalted Orb",
      "chaosEquivalent": 10.0,
      "detailsId": "exalted-orb",
      "pay": {
        "count": 5,
        "value": 0.1167,
        "listing_count": 17
      },
      "receive": {
        "count": 44,
        "value": 10.0,
        "listing_count": 143
      },
      "sparkLine": {
        "totalChange": -9.09,
        "data": [0, -0.84, -1.47, -1.68, -9.09, -9.09, -9.09]
      }
    }
  ]
}
```

### Item Overview Response

```json
{
  "lines": [
    {
      "id": 1388,
      "name": "Tabula Rasa",
      "icon": "https://web.poecdn.com/gen/image/...",
      "baseType": "Simple Robe",
      "chaosValue": 4.0,
      "exaltedValue": 0.74,
      "divineValue": 0.03,
      "count": 379,
      "listingCount": 6833,
      "detailsId": "tabula-rasa-simple-robe-6l"
    }
  ]
}
```

---

## Usage Examples

### Example 1: Get Currency Prices

```python
import requests

def get_currency_prices(league="Keepers"):
    url = "https://poe.ninja/api/data/currencyoverview"
    params = {
        "league": league,
        "type": "Currency",
        "language": "en"
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    
    for currency in data.get("lines", []):
        print(f"{currency['currencyTypeName']}: {currency['chaosEquivalent']} chaos")
    
    return data

# Usage
prices = get_currency_prices("Keepers")
```

### Example 2: Find Specific Item Price

```python
def find_item_price(league, item_type, item_name):
    url = "https://poe.ninja/api/data/itemoverview"
    params = {
        "league": league,
        "type": item_type,
        "language": "en"
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    
    for item in data.get("lines", []):
        if item.get("name", "").lower() == item_name.lower():
            return {
                "name": item["name"],
                "chaos_value": item.get("chaosValue", 0),
                "exalted_value": item.get("exaltedValue", 0),
                "listing_count": item.get("listingCount", 0)
            }
    
    return None

# Usage
tabula = find_item_price("Keepers", "UniqueArmour", "Tabula Rasa")
print(f"Tabula Rasa: {tabula['chaos_value']} chaos")
```

### Example 3: Get Top Expensive Items

```python
def get_top_items(league, item_type, limit=10):
    url = "https://poe.ninja/api/data/itemoverview"
    params = {
        "league": league,
        "type": item_type,
        "language": "en"
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    
    # Sort by chaos value (descending)
    items = sorted(
        data.get("lines", []),
        key=lambda x: x.get("chaosValue", 0),
        reverse=True
    )
    
    return items[:limit]

# Usage
top_weapons = get_top_items("Keepers", "UniqueWeapon", limit=5)
for weapon in top_weapons:
    print(f"{weapon['name']}: {weapon['chaosValue']} chaos")
```

---

## Important Notes

### 1. League Name Formatting

- League names are **case-sensitive**
- Use shortened names (e.g., `"Keepers"` not `"Keepers of the Flame"`)
- Test variations if a league name doesn't work

### 2. Rate Limiting

- The API has rate limits (typically returns HTTP 429 when exceeded)
- Implement exponential backoff for retries
- Add delays between requests when making multiple calls
- Recommended: 0.5-1 second delay between requests

### 3. Data Freshness

- Data is updated frequently but not in real-time
- Currency prices can change rapidly
- Consider caching responses for a few minutes

### 4. User-Agent Header

- Always include a User-Agent header in requests
- Example: `"User-Agent": "YourApp/1.0 (contact@example.com)"`

### 5. Error Responses

- `404` - League or item type not found
- `429` - Rate limit exceeded (check `Retry-After` header)
- `500` - Server error (retry later)

---

## Rate Limiting

### Handling Rate Limits

```python
import time
import requests

def make_request_with_retry(url, params, max_retries=3):
    headers = {
        "User-Agent": "YourApp/1.0 (contact@example.com)",
        "Accept": "application/json"
    }
    
    for attempt in range(max_retries):
        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 60))
            print(f"Rate limited! Waiting {retry_after} seconds...")
            time.sleep(retry_after)
            continue
        
        response.raise_for_status()
        return response.json()
    
    raise Exception("Max retries exceeded")
```

### Best Practices

- Cache responses when possible
- Batch requests when you can
- Use appropriate delays between requests
- Monitor for 429 responses and adjust request frequency

---

## Error Handling

### Common Errors and Solutions

| Error Code | Meaning | Solution |
|-----------|---------|----------|
| `400` | Bad Request | Check parameters (league name, item type) |
| `404` | Not Found | League or item type doesn't exist |
| `429` | Too Many Requests | Wait and retry (check `Retry-After` header) |
| `500` | Server Error | Retry later |

### Example Error Handling

```python
import requests
from requests.exceptions import HTTPError, RequestException

def safe_api_request(url, params):
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    
    except HTTPError as e:
        if e.response.status_code == 429:
            retry_after = int(e.response.headers.get("Retry-After", 60))
            print(f"Rate limited. Retry after {retry_after} seconds")
        elif e.response.status_code == 404:
            print("League or item type not found")
        else:
            print(f"HTTP Error: {e}")
        raise
    
    except RequestException as e:
        print(f"Request failed: {e}")
        raise
```

---

## Testing

The project includes a test script (`poe_api_test.py`) that demonstrates:

- ✅ Fetching currency data
- ✅ Fetching item data
- ✅ Testing league name variations
- ✅ Error handling and rate limiting
- ✅ Finding specific items/currencies

### Running Tests

```bash
# Activate virtual environment
source venv/bin/activate

# Run tests
python poe_api_test.py
```

---

## Resources

- **poe.ninja Website**: https://poe.ninja/
- **Path of Exile Official API**: https://www.pathofexile.com/developer/docs
- **Path of Exile Wiki**: https://www.poewiki.net/
- **GitHub API Documentation**: https://github.com/ayberkgezer/poe.ninja-API-Document

---

## License

This documentation and test script are provided as-is for educational and development purposes. poe.ninja API is maintained by the community and subject to their terms of service.

---

## Contributing

If you find issues or have improvements:

1. Test your changes with the provided test script
2. Update this README if API changes occur
3. Document any new endpoints or parameters discovered

---

**Last Updated**: January 2025  
**Current League**: Keepers (Keepers of the Flame)  
**API Status**: Public, No Authentication Required
