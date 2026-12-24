import math
P={'hy':(52.48923,-3.79703),'cov':(52.49667,-3.79222),'cg':(52.50167,-3.77917),'blm':(52.4925,-3.80361),
'rd':(52.59031,-3.73190),'cw':(52.48231,-3.72543),'bh':(52.40395,-3.44473),'pg':(52.42553,-3.43266),'fu':(52.40474,-3.43469),
'pgt':(52.42,-3.43556),'pgf':(52.41389,-3.44417),'nym':(52.46,-3.8338),'mach':(52.590,-3.851),'llani':(52.45,-3.54),'cwmhir':(52.331,-3.390),'caersws':(52.517,-3.432),'clyw':(52.475,-3.613),'maenllwyd159':(52.61347,-3.71944)}
def d(a,b):
    la1,lo1=map(math.radians,P[a]);la2,lo2=map(math.radians,P[b])
    x=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    m=3958.8*2*math.asin(math.sqrt(x))
    y=math.sin(lo2-lo1)*math.cos(la2);xx=math.cos(la1)*math.sin(la2)-math.sin(la1)*math.cos(la2)*math.cos(lo2-lo1)
    br=(math.degrees(math.atan2(y,xx))+360)%360
    pts="N NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW".split()
    return f"{a}->{b}: {m:.2f} mi {br:.0f} {pts[int((br+11.25)//22.5)%16]} ({m*1760:.0f} yd)"
for a,b in [('hy','cov'),('hy','cg'),('hy','blm'),('hy','nym'),('hy','cw'),('cw','llani'),('cw','clyw'),('hy','rd'),('rd','mach'),('rd','maenllwyd159'),('pg','pgt'),('pg','fu'),('bh','fu'),('pg','bh'),('fu','cwmhir'),('pg','caersws'),('cw','pg'),('hy','fu'),('pgt','pgf'),('pg','llani'),('rd','cw')]:
    print(d(a,b))
