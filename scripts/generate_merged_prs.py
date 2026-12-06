import json
import os
import urllib.request
import urllib.parse
from pathlib import Path

USERNAME = "maalideekshith"

QUERY = f"is:pr is:merged author:{USERNAME}"

url = (
    "https://api.github.com/search/issues"
    f"?q={urllib.parse.quote(QUERY)}"
)

request = urllib.request.Request(
    url,
    headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        "X-GitHub-Api-Version": "2022-11-28",
    },
)

with urllib.request.urlopen(request) as response:
    data = json.loads(response.read())

count = data["total_count"]

svg = '''<svg xmlns="http://www.w3.org/2000/svg"
     width="480" height="180" viewBox="0 0 480 180">

<defs>
    <linearGradient id="gradient" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#a78bfa"/>
        <stop offset="100%" stop-color="#6366f1"/>
    </linearGradient>

    <filter id="glow">
        <feGaussianBlur stdDeviation="5" result="blur"/>
        <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
        </feMerge>
    </filter>

    <style>
        .title {
            font: 600 17px 'Segoe UI', sans-serif;
            fill: #a78bfa;
        }

        .number {
            font: 700 58px 'Segoe UI', sans-serif;
            fill: url(#gradient);
            filter: url(#glow);
            animation: pulse 2s ease-in-out infinite;
        }

        .subtitle {
            font: 12px 'Segoe UI', sans-serif;
            fill: #9ca3af;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.75; }
        }

        .line {
            animation: shine 3s linear infinite;
        }

        @keyframes shine {
            0% { opacity: 0.3; }
            50% { opacity: 1; }
            100% { opacity: 0.3; }
        }
    </style>
</defs>

<rect width="479" height="179" rx="14"
      fill="#1a1b27"
      stroke="#49416b"
      stroke-width="1"/>

<text x="30" y="38" class="title">
    ✦ MERGED PULL REQUESTS
</text>

<text x="30" y="112" class="number">
    __COUNT__
</text>

<text x="32" y="143" class="subtitle">
    Successfully merged into open source
</text>

<circle cx="425" cy="85" r="27"
        fill="#8b5cf6" opacity="0.12"/>

<g transform="translate(405,65)"
   stroke="#a78bfa"
   stroke-width="3"
   fill="none"
   stroke-linecap="round"
   stroke-linejoin="round">

    <circle cx="7" cy="7" r="5"/>
    <circle cx="27" cy="27" r="5"/>
    <path d="M7 12 V18 Q7 27 17 27 H22"/>
    <path d="M22 22 L27 27 L22 32"/>

</g>

<rect x="30" y="160" width="420" height="2"
      rx="1" fill="url(#gradient)" class="line"/>

</svg>
'''

svg = svg.replace("__COUNT__", str(count))

output = Path("assets/merged-prs.svg")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(svg, encoding="utf-8")

print(f"Successfully generated merged PR card: {count}")