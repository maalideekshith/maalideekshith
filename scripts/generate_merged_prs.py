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
     MERGED PULL REQUESTS
</text>

<text x="30" y="112" class="number">
    __COUNT__
</text>

<text x="32" y="143" class="subtitle">
    Successfully merged into open source
</text>

<!-- Animated merge icon background -->
<circle cx="425" cy="85" r="30"
        fill="#8b5cf6" opacity="0.10">
    <animate attributeName="r"
             values="25;32;25"
             dur="2.5s"
             repeatCount="indefinite"/>
    <animate attributeName="opacity"
             values="0.08;0.22;0.08"
             dur="2.5s"
             repeatCount="indefinite"/>
</circle>

<!-- Rotating outer ring -->
<circle cx="425" cy="85" r="25"
        fill="none"
        stroke="#8b5cf6"
        stroke-width="1.5"
        stroke-dasharray="5 7"
        opacity="0.7">
    <animateTransform
        attributeName="transform"
        type="rotate"
        from="0 425 85"
        to="360 425 85"
        dur="8s"
        repeatCount="indefinite"/>
</circle>

<!-- Merge connection -->
<g stroke="#c4b5fd"
   stroke-width="3"
   fill="none"
   stroke-linecap="round"
   stroke-linejoin="round">

    <path d="M415 70 V80 Q415 85 425 85 H435">
        <animate attributeName="stroke-dasharray"
                 values="0 50;50 0"
                 dur="2s"
                 repeatCount="indefinite"/>
    </path>

    <path d="M425 85 V100"/>

</g>

<!-- Animated nodes -->
<g fill="#a78bfa">
    <circle cx="415" cy="70" r="4">
        <animate attributeName="r"
                 values="4;6;4"
                 dur="1.5s"
                 repeatCount="indefinite"/>
    </circle>

    <circle cx="435" cy="85" r="4">
        <animate attributeName="r"
                 values="4;6;4"
                 dur="1.5s"
                 begin="0.5s"
                 repeatCount="indefinite"/>
    </circle>

    <circle cx="425" cy="100" r="4">
        <animate attributeName="r"
                 values="4;6;4"
                 dur="1.5s"
                 begin="1s"
                 repeatCount="indefinite"/>
    </circle>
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