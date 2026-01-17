"""
Path of Exile API Test Script - poe.ninja API

This script demonstrates how to make API requests to the poe.ninja API,
which provides Path of Exile economy data without requiring authentication.

Prerequisites:
- Python 3.7+
- requests library (pip install requests)

No authentication required! All endpoints are public.
"""

import requests
import time
import json
from datetime import datetime
from typing import Optional, Dict, Any, List


# ============================================================================
# Configuration
# ============================================================================
POE_NINJA_BASE_URL = "https://poe.ninja/api/data"
POE_OFFICIAL_API_BASE = "https://api.pathofexile.com"

# Common leagues (you can change this to any active league)
DEFAULT_LEAGUE = "Keepers"

# Available currency types for currencyoverview
CURRENCY_TYPES = ["Currency", "Fragment"]

# Available item types for itemoverview
ITEM_TYPES = [
    "UniqueWeapon",
    "UniqueArmour",
    "UniqueAccessory",
    "UniqueFlask",
    "UniqueJewel",
    "UniqueRelic",
    "SkillGem",
    "ClusterJewel",
    "Oil",
    "Incubator",
    "Scarab",
    "Fossil",
    "Resonator",
    "Essence",
    "DivinationCard",
    "Prophecy",
    "Beast",
    "BaseType",
    "HelmetEnchant",
    "UniqueMap",
    "Map",
    "BlightedMap",
    "BlightRavagedMap",
    "UniqueJewel",
    "DeliriumOrb",
    "Invitation",
    "Artifact",
    "Memory",
]


# ============================================================================
# API Request Functions
# ============================================================================

def make_request(url: str, params: Optional[Dict] = None, max_retries: int = 3) -> Dict[str, Any]:
    """
    Makes a request to poe.ninja API with error handling and rate limiting.
    
    Args:
        url: Full URL to request
        params: Query parameters
        max_retries: Maximum number of retry attempts
        
    Returns:
        JSON response as dictionary
    """
    headers = {
        "User-Agent": "PoE-API-Test/1.0 (contact@example.com)",
        "Accept": "application/json",
    }
    
    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            # Handle rate limiting
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", 60))
                print(f"⚠️  Rate limited! Waiting {retry_after} seconds...")
                time.sleep(retry_after)
                continue
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.HTTPError as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"⚠️  HTTP Error {e.response.status_code}, retrying in {wait_time}s...")
                time.sleep(wait_time)
            else:
                print(f"✗ HTTP Error: {e}")
                print(f"Response: {response.text[:200]}")
                raise
        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(f"⚠️  Request Error, retrying in {wait_time}s...")
                time.sleep(wait_time)
            else:
                print(f"✗ Request Error: {e}")
                raise
    
    raise Exception("Max retries exceeded")


def get_currency_overview(league: str, currency_type: str = "Currency", language: str = "en") -> Dict[str, Any]:
    """
    Gets currency overview data from poe.ninja.
    
    Args:
        league: League name (e.g., "Standard", "Hardcore", "Affliction")
        currency_type: Type of currency ("Currency" or "Fragment")
        language: Language code (default: "en")
        
    Returns:
        Dictionary containing currency data
    """
    url = f"{POE_NINJA_BASE_URL}/currencyoverview"
    params = {
        "league": league,
        "type": currency_type,
        "language": language,
    }
    return make_request(url, params)


def get_item_overview(league: str, item_type: str, language: str = "en") -> Dict[str, Any]:
    """
    Gets item overview data from poe.ninja.
    
    Args:
        league: League name (e.g., "Standard", "Hardcore", "Affliction")
        item_type: Type of item (e.g., "UniqueWeapon", "SkillGem", "Map")
        language: Language code (default: "en")
        
    Returns:
        Dictionary containing item data
    """
    url = f"{POE_NINJA_BASE_URL}/itemoverview"
    params = {
        "league": league,
        "type": item_type,
        "language": language,
    }
    return make_request(url, params)


def get_leagues_from_official_api(realm: str = "pc", league_type: str = "main") -> List[Dict[str, Any]]:
    """
    Gets list of leagues from the official Path of Exile API.
    
    Args:
        realm: Realm to query (pc, xbox, sony)
        league_type: Type of league (main, event, etc.)
        
    Returns:
        List of league dictionaries
    """
    url = f"{POE_OFFICIAL_API_BASE}/league"
    params = {
        "realm": realm,
        "type": league_type,
    }
    
    headers = {
        "User-Agent": "PoE-API-Test/1.0 (contact@example.com)",
        "Accept": "application/json",
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"   ⚠️  Error fetching leagues from official API: {e}")
        return []


def test_league_name_with_poeninja(league_name: str) -> bool:
    """
    Tests if a league name works with poe.ninja API.
    
    Args:
        league_name: League name to test
        
    Returns:
        True if the league name works, False otherwise
    """
    try:
        # Try to get currency data - if it works, the league name is valid
        data = get_currency_overview(league_name, "Currency")
        lines = data.get("lines", [])
        return len(lines) > 0
    except Exception:
        return False


# ============================================================================
# Data Processing Functions
# ============================================================================

def format_currency_data(data: Dict[str, Any], limit: int = 10) -> None:
    """
    Formats and prints currency data in a readable way.
    
    Args:
        data: Currency overview data from API
        limit: Maximum number of items to display
    """
    lines = data.get("lines", [])
    if not lines:
        print("   No currency data found.")
        return
    
    print(f"\n   Found {len(lines)} currencies. Showing top {min(limit, len(lines))}:")
    print(f"   {'Currency Name':<30} {'Chaos Value':<15} {'Details ID':<20}")
    print("   " + "-" * 65)
    
    for item in lines[:limit]:
        name = item.get("currencyTypeName", "Unknown")
        chaos_equiv = item.get("chaosEquivalent", 0)
        details_id = item.get("detailsId", "N/A")
        print(f"   {name:<30} {chaos_equiv:<15.2f} {details_id:<20}")


def format_item_data(data: Dict[str, Any], limit: int = 10) -> None:
    """
    Formats and prints item data in a readable way.
    
    Args:
        data: Item overview data from API
        limit: Maximum number of items to display
    """
    lines = data.get("lines", [])
    if not lines:
        print("   No item data found.")
        return
    
    print(f"\n   Found {len(lines)} items. Showing top {min(limit, len(lines))}:")
    print(f"   {'Item Name':<40} {'Chaos Value':<15} {'Count':<10}")
    print("   " + "-" * 65)
    
    for item in lines[:limit]:
        name = item.get("name", "Unknown")
        chaos_value = item.get("chaosValue", 0)
        count = item.get("count", 0)
        print(f"   {name:<40} {chaos_value:<15.2f} {count:<10}")


# ============================================================================
# Test Functions
# ============================================================================

def test_currency_overview(league: str = DEFAULT_LEAGUE):
    """Tests currency overview endpoints."""
    print("=" * 70)
    print("Currency Overview Test")
    print("=" * 70)
    
    for currency_type in CURRENCY_TYPES:
        print(f"\n📊 Testing {currency_type} overview for league: {league}")
        try:
            data = get_currency_overview(league, currency_type)
            print(f"   ✓ Successfully retrieved {currency_type} data")
            format_currency_data(data, limit=10)
        except Exception as e:
            print(f"   ✗ Failed to get {currency_type} data: {e}")


def test_item_overview(league: str = DEFAULT_LEAGUE, item_types: Optional[List[str]] = None):
    """Tests item overview endpoints."""
    print("\n" + "=" * 70)
    print("Item Overview Test")
    print("=" * 70)
    
    if item_types is None:
        # Test a few common item types by default
        item_types = ["UniqueWeapon", "UniqueArmour", "SkillGem", "Map", "DivinationCard"]
    
    for item_type in item_types:
        print(f"\n📦 Testing {item_type} overview for league: {league}")
        try:
            data = get_item_overview(league, item_type)
            print(f"   ✓ Successfully retrieved {item_type} data")
            format_item_data(data, limit=10)
            time.sleep(0.5)  # Small delay to be respectful to the API
        except Exception as e:
            print(f"   ✗ Failed to get {item_type} data: {e}")


def test_specific_currency(league: str = DEFAULT_LEAGUE, currency_name: str = "Exalted Orb"):
    """Tests getting specific currency information."""
    print("\n" + "=" * 70)
    print(f"Specific Currency Test: {currency_name}")
    print("=" * 70)
    
    try:
        data = get_currency_overview(league, "Currency")
        lines = data.get("lines", [])
        
        # Find the specific currency
        found = False
        for item in lines:
            if item.get("currencyTypeName", "").lower() == currency_name.lower():
                print(f"\n   ✓ Found {currency_name}:")
                print(f"   {json.dumps(item, indent=4)}")
                found = True
                break
        
        if not found:
            print(f"\n   ⚠️  {currency_name} not found in currency list.")
            print(f"   Available currencies (first 10):")
            for item in lines[:10]:
                print(f"      - {item.get('currencyTypeName')}")
                
    except Exception as e:
        print(f"   ✗ Failed to get currency data: {e}")


def test_specific_item(league: str = DEFAULT_LEAGUE, item_type: str = "UniqueWeapon", item_name: str = "Tabula Rasa"):
    """Tests getting specific item information."""
    print("\n" + "=" * 70)
    print(f"Specific Item Test: {item_name} ({item_type})")
    print("=" * 70)
    
    try:
        data = get_item_overview(league, item_type)
        lines = data.get("lines", [])
        
        # Find the specific item
        found = False
        for item in lines:
            if item.get("name", "").lower() == item_name.lower():
                print(f"\n   ✓ Found {item_name}:")
                print(f"   {json.dumps(item, indent=4)}")
                found = True
                break
        
        if not found:
            print(f"\n   ⚠️  {item_name} not found in {item_type} list.")
            print(f"   Available items (first 10):")
            for item in lines[:10]:
                print(f"      - {item.get('name')}")
                
    except Exception as e:
        print(f"   ✗ Failed to get item data: {e}")


def get_league_info():
    """Gets information about available leagues."""
    print("\n" + "=" * 70)
    print("League Information")
    print("=" * 70)
    print("\n   Common leagues you can use:")
    print("   - Standard")
    print("   - Hardcore")
    print("   - Affliction (or current challenge league)")
    print("   - Affliction Hardcore")
    print("\n   Note: League names are case-sensitive!")


def discover_leagues(realm: str = "pc", league_type: str = "main", show_all: bool = False):
    """
    Discovers available leagues from the official PoE API and tests them with poe.ninja.
    
    Args:
        realm: Realm to query (pc, xbox, sony)
        league_type: Type of league (main, event, etc.)
        show_all: If True, show all leagues; if False, show only current/active ones
    """
    print("\n" + "=" * 70)
    print("League Discovery")
    print("=" * 70)
    
    print(f"\n📡 Fetching leagues from official PoE API (realm: {realm}, type: {league_type})...")
    leagues_data = get_leagues_from_official_api(realm, league_type)
    
    if not leagues_data:
        print("   ✗ Could not fetch leagues from official API")
        return
    
    leagues = leagues_data if isinstance(leagues_data, list) else leagues_data.get("leagues", [])
    
    if not leagues:
        print("   ⚠️  No leagues found in response")
        return
    
    print(f"   ✓ Found {len(leagues)} leagues")
    
    # Filter leagues if needed
    if not show_all:
        # Show current leagues and recent ones
        current_leagues = [l for l in leagues if l.get("current", False)]
        if current_leagues:
            leagues = current_leagues
            print(f"   Filtering to {len(leagues)} current league(s)")
    
    # Display leagues
    print(f"\n   {'League Name':<40} {'Current':<10} {'Start Date':<15} {'End Date':<15}")
    print("   " + "-" * 80)
    
    for league in leagues[:20]:  # Show first 20
        name = league.get("name", "Unknown")
        current = "✓" if league.get("current", False) else ""
        start = league.get("startAt", "N/A")
        end = league.get("endAt", "N/A")
        
        # Format dates if they exist
        if start and start != "N/A":
            try:
                start_dt = datetime.fromisoformat(start.replace("Z", "+00:00"))
                start = start_dt.strftime("%Y-%m-%d")
            except:
                pass
        
        if end and end != "N/A":
            try:
                end_dt = datetime.fromisoformat(end.replace("Z", "+00:00"))
                end = end_dt.strftime("%Y-%m-%d")
            except:
                pass
        
        print(f"   {name:<40} {current:<10} {start:<15} {end:<15}")
    
    if len(leagues) > 20:
        print(f"\n   ... and {len(leagues) - 20} more leagues")
    
    # Find current league
    current_league = next((l for l in leagues if l.get("current", False)), None)
    if current_league:
        print(f"\n   🎯 Current League: {current_league.get('name')}")
    
    return leagues


def test_league_variations(base_name: str):
    """
    Tests different variations of a league name to find which one works with poe.ninja.
    
    Args:
        base_name: Base league name (e.g., "Keepers of the Flame")
    """
    print("\n" + "=" * 70)
    print(f"Testing League Name Variations: {base_name}")
    print("=" * 70)
    
    # Generate variations
    variations = [
        base_name,  # Original
        base_name.replace(" of the ", " "),  # "Keepers Flame"
        base_name.split()[0],  # First word only: "Keepers"
        base_name.replace(" ", ""),  # No spaces: "KeepersoftheFlame"
        base_name.lower(),  # Lowercase
        base_name.upper(),  # Uppercase
        base_name.title(),  # Title case
        "-".join(base_name.split()),  # Hyphenated: "Keepers-of-the-Flame"
        "_".join(base_name.split()),  # Underscored: "Keepers_of_the_Flame"
    ]
    
    # Remove duplicates while preserving order
    seen = set()
    unique_variations = []
    for v in variations:
        if v not in seen:
            seen.add(v)
            unique_variations.append(v)
    
    print(f"\n   Testing {len(unique_variations)} variations...")
    print(f"   {'Variation':<40} {'Works with poe.ninja':<20}")
    print("   " + "-" * 60)
    
    working_variations = []
    
    for variation in unique_variations:
        works = test_league_name_with_poeninja(variation)
        status = "✓ YES" if works else "✗ NO"
        print(f"   {variation:<40} {status:<20}")
        
        if works:
            working_variations.append(variation)
            # If it works, try to get some data to confirm
            try:
                data = get_currency_overview(variation, "Currency")
                count = len(data.get("lines", []))
                print(f"      → Found {count} currencies")
            except:
                pass
        
        time.sleep(0.3)  # Small delay between requests
    
    if working_variations:
        print(f"\n   ✅ Working variation(s): {', '.join(working_variations)}")
        return working_variations[0]  # Return the first working one
    else:
        print(f"\n   ⚠️  No working variations found. The league might not be available on poe.ninja yet.")
        return None


# ============================================================================
# Main Function
# ============================================================================

def main():
    """Main function to run all tests."""
    print("\n" + "=" * 70)
    print("Path of Exile API Test Script - poe.ninja API")
    print("=" * 70)
    print("\nThis script tests public poe.ninja API endpoints.")
    print("No authentication required!")
    
    # Test 1: Discover leagues from official API
    leagues = discover_leagues(realm="pc", league_type="main", show_all=False)
    
    # Test 2: Test "Keepers of the Flame" variations
    print("\n" + "=" * 70)
    print("Testing 'Keepers of the Flame' League Variations")
    print("=" * 70)
    working_league = test_league_variations("Keepers of the Flame")
    
    # Use working league or default
    league = working_league if working_league else DEFAULT_LEAGUE
    
    if working_league:
        print(f"\n🎯 Using working league: {working_league}")
    else:
        print(f"\n⚠️  Using default league: {DEFAULT_LEAGUE}")
    
    # Test 3: Currency Overview
    test_currency_overview(league)
    
    # Test 4: Item Overview (selected types)
    test_item_overview(league, item_types=["UniqueWeapon", "SkillGem", "Map"])
    
    # Test 5: Specific Currency
    test_specific_currency(league, "Exalted Orb")
    
    # Test 6: Specific Item
    test_specific_item(league, "UniqueArmour", "Tabula Rasa")
    
    print("\n" + "=" * 70)
    print("Tests Complete!")
    print("=" * 70)
    print("\n💡 Tip: You can modify the script to test different:")
    print("   - Leagues (change DEFAULT_LEAGUE or pass league parameter)")
    print("   - Item types (see ITEM_TYPES list)")
    print("   - Currency types (Currency or Fragment)")
    print("\n📚 Available item types:")
    for i, item_type in enumerate(ITEM_TYPES, 1):
        print(f"   {i:2d}. {item_type}")


if __name__ == "__main__":
    main()
