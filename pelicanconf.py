#!/usr/bin/env python3
# -*- coding: utf-8 -*-

AUTHOR = 'Matt Johnson'
SITENAME = 'The Johnson Lab'
SITESUBTITLE = 'Plant Evolutionary Genomics & Bryophyte Biology'
SITEURL = ''  # Leave blank for local development; set to 'https://mossmatters.com' in publishconf.py

PATH = 'content'
TIMEZONE = 'America/Chicago'
DEFAULT_LANG = 'en'

# --- 1. Theme Setup (Attila) ---
try:
    import attila
    THEME = attila.get_path()
except ImportError:
    THEME = 'themes/attila'

# Override specific templates (like category.html for team & papers) without editing the theme
THEME_TEMPLATES_OVERRIDES = ['templates']
INDEX_SAVE_AS = ''  # Prevents the default all-posts feed from overwriting index.html

# Attila Header & Appearance
# Set to a path in your assets folder (e.g., '/assets/images/banner.jpg') or use a solid color:
HOME_COVER = '/assets/images/banner.jpg'
HOME_COLOR = '#2e5a44'  # Fallback moss-green header color if HOME_COVER isn't found

# --- 2. Navigation Menu ---
DISPLAY_PAGES_ON_MENU = False
SHOW_CATEGORIES_ON_MENU = False  # We define explicit menu order below
MENUITEMS = (
    ('Home', '/'),
    ('Team', '/team/'),
    ('Papers', '/paper/'),
    ('Projects', '/projects/'),
    ('Protocols', '/protocols/'),
    ('Herbarium', '/herbarium/'),
    ('News', '/blog/'),
    ('About', '/about/'),
    ('Join', '/join/'),
)



SOCIAL = (
    ('github', 'https://github.com'),
)

# --- 3. Parsing Your Jekyll Folders & YAML Front Matter ---
PLUGINS = ['yaml_metadata']

# Extract date and slug from YYYY-MM-DD-slug.md filenames
FILENAME_METADATA = r'(?P<date>\d{4}-\d{2}-\d{2})-(?P<slug>.*)'

# Assign category from the top-level folder inside content/ (team, papers, news, etc.)
USE_FOLDER_AS_CATEGORY = True
PATH_METADATA = r'(?P<category>[^/]+)/.*'

# --- 4. Clean URL Structure ---
CATEGORY_URL = '{slug}/'
CATEGORY_SAVE_AS = '{slug}/index.html'

ARTICLE_URL = '{category}/{slug}/'
ARTICLE_SAVE_AS = '{category}/{slug}/index.html'

PAGE_URL = '{slug}/'
PAGE_SAVE_AS = '{slug}/index.html'

ARCHIVES_URL = 'archive/'
ARCHIVES_SAVE_AS = 'archive/index.html'

TAGS_URL = 'tags/'
TAGS_SAVE_AS = 'tags/index.html'

CATEGORIES_URL = 'categories/'
CATEGORIES_SAVE_AS = 'categories/index.html'

AUTHORS_URL = 'authors/'
AUTHORS_SAVE_AS = 'authors/index.html'

TAG_URL = 'tag/{slug}/'
TAG_SAVE_AS = 'tag/{slug}/index.html'

AUTHOR_URL = 'author/{slug}/'
AUTHOR_SAVE_AS = 'author/{slug}/index.html'


# --- 5. Static Assets & Pagination ---
STATIC_PATHS = ['assets']
EXTRA_PATH_METADATA = {
    'assets/favicon.ico': {'path': 'favicon.ico'},
}

DEFAULT_PAGINATION = 10
PAGINATION_PATTERNS = (
    (1, '{base_name}/', '{base_name}/index.html'),
    (2, '{base_name}/page/{number}/', '{base_name}/page/{number}/index.html'),
)

# --- 6. Disable Feeds During Local Development ---
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
RELATIVE_URLS = True

import re

def link_authors(authors_str, dates, siteurl=''):
    if not authors_str:
        return ''
    
    # Build lookup of team members from Pelican's global dates list
    team = [a for a in dates if getattr(a.category, 'name', '') == 'team']
    
    # Strip any legacy <b><u>...</b></u> formatting tags from old Jekyll papers
    result = re.sub(r'</?(?:b|u|strong)>', '', str(authors_str))
    
    for member in team:
        clean_name = member.title.strip()
        parts = clean_name.split()
        if len(parts) < 2:
            continue
        last_name = re.escape(parts[-1])
        first_initial = re.escape(parts[0][0])
        
        # Match formats like:
        # 1. "M.G. Johnson", "M. Johnson", or "Matt Johnson"
        # 2. "Johnson MG" or "Johnson M"
        pattern = re.compile(
            rf'\b(?:{first_initial}[A-Za-z\.]*\s+{last_name}|{last_name}\s+{first_initial}[A-Za-z\.]*)\b',
            re.IGNORECASE
        )
        
        url = f"{siteurl}/{member.url}"
        result = pattern.sub(lambda m: f'<a href="{url}">{m.group(0)}</a>', result)
        
    return result

JINJA_FILTERS = {
    'link_authors': link_authors,
}

