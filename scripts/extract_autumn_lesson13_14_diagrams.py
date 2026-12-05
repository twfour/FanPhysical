#!/usr/bin/env python3
"""Extract printed diagrams for Autumn lessons 13+14 from rendered PDF pages."""
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT=Path(__file__).resolve().parents[1]
PAGES=Path('/tmp/autumn13-14-pages-path').read_text().strip()
OUT=ROOT/'assets/problem-images/autumn-lesson13-14'
CROPS={
 'course-01':(1,(650,290,1130,490)),'course-02':(1,(505,565,1135,805)),
 'course-03':(1,(715,890,1140,1095)),'course-04':(1,(955,1125,1150,1265)),
 'course-05':(1,(745,1420,1135,1660)),'course-07':(2,(700,585,1135,810)),
 'course-08':(2,(665,865,1125,1120)),'course-09':(2,(720,1220,1135,1515)),
 'course-10':(2,(700,1460,1145,1840)),'homework-02':(3,(665,330,1120,580)),
 'homework-03':(3,(610,620,1135,855)),'homework-04':(3,(255,880,870,1200)),
 'homework-05':(3,(720,1420,1135,1670)),'homework-06':(4,(270,180,1135,580)),
 'homework-07':(4,(710,545,1135,855)),'homework-08':(4,(585,850,1135,1195)),
 'homework-09':(4,(735,1195,1135,1470)),'homework-10':(4,(790,1470,1135,1815)),
}

def main():
 OUT.mkdir(parents=True,exist_ok=True)
 for name,(page,box) in CROPS.items():
  image=Image.open(Path(PAGES)/f'page-{page}.png').convert('RGB').crop(box)
  image=ImageEnhance.Contrast(image).enhance(1.08)
  image.save(OUT/f'{name}.webp','WEBP',quality=88,method=6)
 print(f'extracted {len(CROPS)} diagrams to {OUT}')
if __name__=='__main__':main()
