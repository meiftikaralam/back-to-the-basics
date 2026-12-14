import os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser('~/workspace/back-to-the-basics/video/2026-12-12')
W, H = 1920, 1080
BG = (10, 46, 36); ACCENT = (240, 140, 40); WHITE = (245, 245, 240); MUTED = (180, 205, 195)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

segments = [
 ("Back to the Basics", "December 12, 2026. Payments, agents, and delivery systems, explained in simple words.",
  "Back to the Basics. December 12, 2026. Today's news, in short. Retailers in India want a minimum order size for quick commerce apps. Amazon is expanding its minutes delivery in India while a rival pulls back. Drones are expanding in the United States. And in Maharashtra, food inspectors suspended licences at delivery warehouses."),
 ("Retailers in India ask for a Rs 1,000 minimum order", "Average order today: about Rs 525. The floor would be roughly double.",
  "Kirana stores are the small neighbourhood grocery shops of India. Their association asked the central government on December 9 for a rule: quick commerce apps like Blinkit, Zepto, and Swiggy Instamart should not accept orders below one thousand rupees, about ten dollars eighty. The reason is simple. The average order today is about 525 rupees on Blinkit and 506 on Instamart. The association estimates about 200,000 kirana stores have shut in big cities as these apps grew. This is a proposal, not a law. If it becomes law, bigger orders change the delivery system underneath: fewer orders, fuller bags, and more time to group nearby deliveries into one trip. That grouping time is called the batching window."),
 ("Amazon Now pushes toward 300 cities in India", "Catalogue could grow up to 10 times. Orders are picked from dark stores.",
  "Amazon Now is Amazon's delivery in minutes service in India. On December 10, its country manager said 300 cities is a milestone and Amazon will not stop there. Reports disagree on the current count, 170 cities in one report and 150 in another. This expansion runs against the direction of rivals. Swiggy is pulling Instamart back from smaller cities. Amazon is choosing to grow. Growth has a technical cost. The minutes catalogue holds a few thousand products today and could grow up to ten times. These orders are picked from dark stores, which are small warehouses set up only for online orders, with no customers walking in. More products in a small warehouse means harder picking and more risk that an item is out of stock."),
 ("Swiggy shares rise more than 22 percent in three sessions", "Investors reward lower losses. Every store must pass orders per day.",
  "Swiggy is an Indian food delivery and quick commerce company. Its shares rose for a third straight session on December 11, up more than 22 percent in three sessions. The rise followed the Instamart pullback from about ten smaller cities. Investors are rewarding lower losses. Behind this is a simple number every store must pass. Orders per store per day must cover rent, staff, and rider cost. When a store cannot pass that number, it closes. That per order profit or loss is called unit economics."),
 ("Wing and DoorDash plan drone delivery in 50 communities", "One system decides: Dasher, drone, or robot. Average flight under four minutes.",
  "Wing is Alphabet's drone delivery company. DoorDash is a United States delivery marketplace. On December 7 they announced drone delivery in 50 communities across 10 metros in 2027, and groceries from DashMart join restaurant food. Weekly drone deliveries more than doubled between May to June and October to November, and the average flight takes under four minutes. These are company figures. Underneath, one system makes the choice. DoorDash's Autonomous Delivery Platform decides in real time whether a Dasher, a drone, or a robot takes each order. Wing flies the package. DoorDash decides which vehicle serves the order."),
 ("Wing and Walmart start drone delivery in Tampa Bay", "Up to 2.75 pounds, as fast as 30 minutes. The store is the starting point.",
  "Wing and Walmart started drone delivery in Tampa Bay, Florida on December 9. Three Walmart Supercenters are live, and a fourth store follows soon. Orders weigh up to 2.75 pounds and can arrive in as little as 30 minutes, company figures. The store itself is the starting point. No dark store is built for this service. A drone and a ground robot give the customer different experiences. The drone drops the package from above, fast, but only light items and only in clear sky. The robot rolls to the doorstep, slower, and handles stairs and gates."),
 ("Maharashtra suspends 18 food licences", "Zepto Ghatkopar scored 77 of 186 marks. A suspended store leaves the network at once.",
  "The Maharashtra Food and Drug Administration in India inspected food sites on December 7 and 8. It suspended 18 licences. Zepto's facility in Ghatkopar East, Mumbai scored 77 of 186 marks, 41.4 percent. Inspectors reported live cockroaches, wrong chiller temperatures, and food waste on the floor. The site must stop receiving, storing, selling, and distributing food until a new inspection verifies the fixes. A suspended store leaves the delivery network at once. Its orders move to the next store, the delivery radius grows, and promise times slip."),
 ("Locus publishes results with baselines", "Weekly execution 75 to 92 percent. Ask every vendor for baseline and period.",
  "Locus is a delivery planning and dispatch software company. It sells software to delivery operators. It runs no stores and no drivers. On December 2, Locus compared nine delivery software platforms. Its own results carry baselines: weekly execution from 75 to 92 percent, and orders without a slot from 3.6 to 1.5 percent. These are vendor figures, and no time periods are stated. Routing software groups orders into routes and re-plans as conditions change. The baseline is the previous way of working, so the improvement can be measured. A result without a baseline and a period cannot be checked. Ask every vendor for both."),
 ("From LinkedIn today", "Lazy Turtel store in Pune. Pico Xpress growth claim. Carriyo on stores.",
  "From LinkedIn today. Lazy Turtel, a kids quick commerce company, opened its first physical store in Pune, India on December 5, after one year of dark store delivery. Pico Xpress says one client grew from one dark store to more than 30 stores in over 20 cities, a company claim, not independently verified. And Carriyo argues the physical store can do the dark store job, because stock already sits in the city. That is today's edition. Read the full stories, with sources, at Back to the Basics."),
]

def slide(i, title, sub):
    img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=ACCENT)
    d.text((110, 80), 'BACK TO THE BASICS', font=ImageFont.truetype(FB, 40), fill=ACCENT)
    d.text((110, 140), 'December 12, 2026', font=ImageFont.truetype(FR, 36), fill=MUTED)
    y = 330
    for line in textwrap.wrap(title, 34):
        d.text((110, y), line, font=ImageFont.truetype(FB, 84), fill=WHITE); y += 104
    y += 30
    for line in textwrap.wrap(sub, 52):
        d.text((110, y), line, font=ImageFont.truetype(FR, 44), fill=MUTED); y += 60
    d.text((110, H-110), 'meiftikaralam.github.io/back-to-the-basics', font=ImageFont.truetype(FR, 34), fill=MUTED)
    p = f'{BASE}/slide-{i:02d}.png'; img.save(p); return p

parts = []
for i, (title, sub, narration) in enumerate(segments):
    png = slide(i, title, sub)
    mp3 = f'{BASE}/audio-{i:02d}.mp3'
    subprocess.run(['/opt/hatch/bin/tts','speak','--text',narration,'--output',mp3], check=True, capture_output=True, text=True)
    dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3], capture_output=True, text=True).stdout.strip())
    part = f'{BASE}/part-{i:02d}.mp4'
    subprocess.run(['ffmpeg','-y','-loop','1','-i',png,'-i',mp3,'-c:v','libx264','-tune','stillimage','-c:a','aac','-b:a','160k','-pix_fmt','yuv420p','-r','30','-t',str(dur+0.6),part], check=True, capture_output=True)
    parts.append(part); print(i, title[:40], round(dur,1),'s')

with open(f'{BASE}/concat.txt','w') as f:
    for p in parts: f.write(f"file '{p}'\n")
out = os.path.expanduser('~/workspace/your_files/back-to-the-basics-2026-12-12-news.mp4')
os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'{BASE}/concat.txt','-c','copy',out], check=True, capture_output=True)
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out], capture_output=True, text=True).stdout.strip())
print('OUT', out, round(dur,1), 'seconds', os.path.getsize(out)//1024, 'KB')
