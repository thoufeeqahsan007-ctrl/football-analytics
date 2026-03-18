from statsbombpy import sb
import pandas as pd
import matplotlib.pyplot as plt
from mplsoccer import Pitch, VerticalPitch

# Load El Clasico
matches = sb.matches(competition_id=11, season_id=26)
match_id = matches.iloc[0]['match_id']
events = sb.events(match_id=match_id)

# Get all pressure events by Barcelona
pressure = events[
    (events['type'] == 'Pressure') &
    (events['team'] == 'Barcelona')
].copy()

pressure['x'] = pressure['location'].apply(lambda loc: loc[0])
pressure['y'] = pressure['location'].apply(lambda loc: loc[1])

print(f"Total pressing events: {len(pressure)}")

# Draw the heatmap
pitch = Pitch(pitch_type='statsbomb', pitch_color='#0d1117', line_color='#ffffff')
fig, ax = pitch.draw(figsize=(14, 9))
fig.set_facecolor('#0d1117')

# Create heatmap
pitch.kdeplot(
    pressure['x'], pressure['y'],
    ax=ax,
    cmap='YlOrRd',
    fill=True,
    levels=50,
    alpha=0.7
)

ax.set_title("Barcelona Pressing Intensity vs Real Madrid\nWhere did Barcelona apply pressure?",
             fontsize=14, color='white', pad=15)

plt.savefig('pressing_heatmap.png', dpi=150, bbox_inches='tight')
print("Done! Open pressing_heatmap.png in your folder")