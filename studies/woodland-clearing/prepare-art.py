"""Derive clearing sprites and its spoken line from checked-in production art."""
from pathlib import Path
import shutil
import cv2 as cv
import numpy as np

root = Path(__file__).resolve().parent
art = cv.imread(str(root.parent / 'v0.10-kindness-short/woodland.png'))
atlas = cv.imread(str(root.parent / 'v0.9.8-acting/assets/bodies.webp'))

def save(name, image, matte):
    # Erode the coverage by one pixel to remove the original light backdrop.
    matte = cv.erode(matte, np.ones((3,3), np.uint8))
    matte = cv.GaussianBlur(matte, (3,3), .65)
    x,y,w,h = cv.boundingRect(matte)
    cv.imwrite(str(root / (name + '.webp')), np.dstack([image,matte])[y:y+h,x:x+w], [cv.IMWRITE_WEBP_QUALITY, 95])

def extract(name, image, threshold, holes=False):
    hi,lo = image.max(2),image.min(2)
    mask = np.uint8(((hi.astype(int)-lo>threshold)|(hi<155))*255)
    count, indices, stats, _ = cv.connectedComponentsWithStats(mask)
    areas = stats[1:,cv.CC_STAT_AREA]
    points = np.flatnonzero(areas > (100 if name=='bird' else areas.max()*.05)) + 1
    matte = np.uint8(np.isin(indices, points)*255)
    contours, _ = cv.findContours(matte, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    cv.drawContours(matte, contours, -1, 255, -1)
    if holes:
        neutral = hi.astype(int)-lo
        matte[235:][(lo[235:]>148)&(neutral[235:]<28)]=0
    save(name,image,matte)

blue = art[635:,580:1000]
outline = [(18,93),(54,81),(64,54),(87,30),(118,16),(150,13),(180,20),(206,33),(231,56),(253,93),(280,120),(304,158),(329,194),(350,244),(344,252),(373,276),(392,293),(387,296),(368,301),(346,300),(309,279),(285,295),(250,311),(215,319),(206,338),(224,341),(223,347),(175,351),(154,349),(156,344),(102,345),(88,342),(99,335),(123,334),(139,319),(104,309),(77,296),(56,277),(36,245),(24,224),(21,198),(25,169),(38,133),(48,111)]
mask = np.zeros(blue.shape[:2],np.uint8)
cv.fillPoly(mask,[np.array(outline)],255)
# The white backdrop also shows through the opening between the two feet.
foot = blue[317:]
light = foot.min(2) > 175
neutral = foot.max(2).astype(int) - foot.min(2) < 30
mask[317:][light & neutral] = 0
save('bird',blue,mask)
for pose in range(5):
    extract('dino' if pose==0 else f'dino-{pose}',atlas[:440,pose*320:(pose+1)*320],24,True)
# Silhouettes traced around the original pair in the woodland painting.
outlines = {
    'perch-left': [(109,255),(121,241),(125,222),(134,203),(151,190),(170,185),(182,188),(193,200),(200,216),(198,236),(195,257),(181,270),(163,272),(144,265),(127,263)],
    'perch-right': [(195,254),(199,230),(207,213),(222,204),(237,201),(251,211),(259,228),(265,251),(260,269),(249,279),(232,281),(215,275),(203,272)]
}
for name, points in outlines.items():
    image=art[:296,95:275]
    matte=np.zeros(image.shape[:2],np.uint8)
    cv.fillPoly(matte,[np.array(points)-[95,0]],255)
    save(name,image,matte)
shutil.copyfile(root.parent/'v0.9.9-dialogue/Kindness.wav', root/'kindness.wav')
