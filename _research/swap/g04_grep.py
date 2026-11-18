import sys,re,glob
# usage: g04_grep.py <filekey> <regex> [ctx]
D="/home/user/historyofwales/_research/need/"
files={"lloyd":["need-g04-J_E_Lloyd_A_History_of_Wales_vol_II.txt","need-g04-Lloyd_vol_II_second_250_000_characters.txt","need-g04-Lloyd_vol_II_third_250_000_characters.txt","need-g04-Lloyd_vol_II_fourth_250_000_characters.txt"],
 "brut":["need-g04-Brut_y_Tywysogion_ab_Ithel_s_Rolls_Series_edition_and_transl.txt","need-g04-Brut_ab_Ithel_second_250_000_characters.txt"],
 "gerald":["need-g04-Gerald_of_Wales_Itinerary_and_Description_of_Wales_Everyman.txt","need-g04-Gerald_Everyman_second_250_000_characters.txt"],
 "barbier":["need-g04-Barbier_The_Age_of_Owain_Gwynedd.txt"],"kildare":["need-g04-k4_fitzgerald_wiki.txt"],"mj":["need-g02-brut_maryjones.txt"]}[sys.argv[1]]
pat=re.compile(sys.argv[2],re.I); ctx=int(sys.argv[3]) if len(sys.argv)>3 else 3
pg=re.compile(r'(?:^|\s)(\d{3})\s*$|^(\d{3})\s')
for f in files:
    L=open(D+f,encoding="utf-8",errors="replace").read().split("\n")
    page="?"
    pages=[]
    for i,l in enumerate(L):
        m=re.match(r'^\s*(\d{1,3})\s+[A-Z][A-Z .\']{5,}\.?\s*$',l) or re.match(r'^[A-Z][A-Z .\']{5,}\.?\s+(\d{1,3})\s*$',l)
        if m: page=m.group(1)
        pages.append(page)
    for i,l in enumerate(L):
        if pat.search(l):
            print(f"--- {f[9:30]} line {i} p.{pages[i]}")
            print("\n".join(L[max(0,i-ctx):i+ctx+1]))
