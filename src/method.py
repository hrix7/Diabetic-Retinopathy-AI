"""Ordinal synthetic spot-density fixtures, not retinal photographs."""
import math,random
from .common import classify
DESCRIPTION='Five ordered synthetic spot-burden classes with radial masking, training-only centroids and quadratic weighted kappa. No real fundus images or retinopathy severity claims.'
def features(data):
 if len(data)!=24 or any(len(row)!=24 for row in data) or any(type(v)!=int or not 0<=v<=255 for row in data for v in row):raise ValueError('24 by 24 byte image required')
 field=[data[y][x] for y in range(24) for x in range(24) if (x-11.5)**2+(y-11.5)**2<100]
 return [sum(v<90 for v in field)/len(field),sum(field)/len(field)/255]
def generate(seed):
 rng=random.Random(seed);rows=[]
 for subject in range(15):
  for label in range(5):
   data=[[0 if (x-11.5)**2+(y-11.5)**2>=100 else rng.randrange(30,80) if rng.random()<.02+.06*label else rng.randrange(130,220) for x in range(24)] for y in range(24)]
   rows.append({'id':f's{subject}-eye{label}','group':f'subject-{subject}','split':['train','train','train','validation','test'][subject%5],'label':label,'data':data})
 return rows
def evaluate(rows):return classify(rows,features,5)
