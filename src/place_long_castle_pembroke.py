"""Castell Penfro, Pembroke Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "penfro"
(places2.py), so the page is place-penfro.html. The new sources for the whole Pembroke set (the castle, the sieges of
1096 and 1648, Harri Tudur's birth, Jasper Tudor and John Poyer) are all kept here, prefix pb-: Edward Laws's History of
Little England beyond Wales (1888), Howell T. Evans's Wales and the Wars of the Roses (1915), C. H. Cooper's Memoir of
Margaret, Countess of Richmond (1874), J. E. Lloyd, Gerald of Wales, Cadw's listing of the castle and the Pembroke Castle
Trust's own history pages. The older keys (lp-, g20-, g03-, b3e-, b3i-, cw-, g46-, gl-, pt- ...) stay where they were and
are reused.
Left out: Laws's hard words about John Poyer and his account of Lord Carbery's threats (EDITORIAL.md: nothing negative
about the people of Welsh history); Evans's line that Edmund Tudor died at Pembroke (the DWB has Carmarthen)."""
from person_long_common import src

LONG, CITES = {}, {}

_LAWS = "https://archive.org/stream/b21781023/b21781023_djvu.txt"
_LAWS_T = "The History of Little England beyond Wales and the Non-Kymric Colony settled in Pembrokeshire"
_LAWS_BY = ("Edward Laws, George Bell and Sons, 1888", "Edward Laws, George Bell a’i Feibion, 1888")
_EV = "https://archive.org/stream/cu31924028052441/cu31924028052441_djvu.txt"
_EV_BY = ("Howell T. Evans, Cambridge University Press, 1915", "Howell T. Evans, Gwasg Prifysgol Caergrawnt, 1915")
_COOP = "https://archive.org/stream/memoirmargaretc00coopgoog/memoirmargaretc00coopgoog_djvu.txt"
_COOP_BY = ("Charles Henry Cooper, ed. J. E. B. Mayor, Cambridge, 1874", "Charles Henry Cooper, gol. J. E. B. Mayor, Caergrawnt, 1874")
_LL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LL_BY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=6314"
_TRUST_BY = ("Pembroke Castle Trust", "Ymddiriedolaeth Castell Penfro")


def _s(short_en, short_cy, title, by, note, url):
    return src(short_en, short_cy, title, by[0], by[1], note[0], note[1], url=url)


def _laws(key, chap, note):
    CITES[key] = _s("Laws, Little England", "Laws, Little England", f"{_LAWS_T}, {chap}", _LAWS_BY, note, _LAWS)


def _ev(key, chap, note):
    CITES[key] = _s("Evans, Wars of the Roses", "Evans, Rhyfeloedd y Rhosynnau", f"Wales and the Wars of the Roses, {chap}",
                    _EV_BY, note, _EV)


# ---------------------------------------------------------------- Laws, Little England beyond Wales (1888)
_laws("pb-laws-wogan", "chapter VIII, pp. 105–106", (
    "Seen from the creek to the north, the Wogan cavern looks like a great water-gate: its mouth is closed with masonry "
    "8 feet thick; J. R. Cobb thought the open herring-bone work of its face wall pre-Norman; a round-headed doorway and two "
    "loops open into it, with another door higher up for taking in stores; a stair, half cut in the rock and half built, "
    "leads from the Wogan, where there was once a well, up to the great hall; the great keep was ‘wanting in Gerald’s day’, "
    "and at the end of the 11th century Pembroke was probably the only stone-built fortress in Pembrokeshire.",
    "O’r gilfach i’r gogledd mae ogof y Wogan yn edrych fel porth dŵr mawr: caewyd ei cheg â gwaith maen 8 troedfedd o "
    "drwch; tybiai J. R. Cobb fod gwaith asgwrn penwaig ei mur blaen yn gynharach na’r Normaniaid; mae drws pen crwn a dwy "
    "saethdwll yn agor iddi, gyda drws arall yn uwch i gymryd nwyddau i mewn; mae grisiau, hanner wedi’u torri yn y graig a "
    "hanner wedi’u codi, yn arwain o’r Wogan, lle bu ffynnon gynt, i fyny i’r neuadd fawr; nid oedd y gorthwr mawr yno yn "
    "nyddiau Gerallt, ac ar ddiwedd yr 11eg ganrif mae’n debyg mai Penfro oedd yr unig gaer gerrig yn Sir Benfro."))
_laws("pb-laws-keep", "chapter XI, pp. 152–153", (
    "William Marshal received the hand of Isabel, the earldom of Pembroke and a great inheritance for his faithful service; "
    "he saw little of his earldom, but added the keep and enlarged the defences; Clark gives him the keep and probably the "
    "design of the whole; the keep is round, 75 feet high, 60 feet across at the foot and 50 at the top, closed by a "
    "vaulted dome, with a basement and three storeys; the first door was on the first floor, reached by a drawbridge; a "
    "carved head looks out between the lights of the second-floor window; Leland: ‘The top of this round towr is gathered "
    "into a rose of stone almost in conum, the top whereof is keverid with a flat mille stone.’",
    "Cafodd William Marshal law Isabel, iarllaeth Penfro ac etifeddiaeth fawr am ei wasanaeth ffyddlon; ychydig a welodd o’i "
    "iarllaeth, ond ychwanegodd y gorthwr a helaethu’r amddiffynfeydd; mae Clark yn rhoi’r gorthwr iddo, a chynllun yr "
    "holl gastell yn ôl pob tebyg; mae’r gorthwr yn grwn, 75 troedfedd o uchder, 60 troedfedd ar draws wrth ei droed a 50 "
    "ar ei ben, wedi’i gau gan gromen gladdgell, gyda seler a thri llawr; roedd y drws cyntaf ar y llawr cyntaf, a phont "
    "godi’n arwain ato; mae pen cerfiedig yn edrych allan rhwng goleuadau ffenestr yr ail lawr; Leland: ‘The top of this "
    "round towr is gathered into a rose of stone…’"))
_laws("pb-laws-jasper", "chapter XVII, pp. 214–217", (
    "Henry VI gave the earldom of Pembroke to his half-brother Jasper Tudor; till then the castle had been ‘a great "
    "defensible barrack’, but Earl Jasper made it his home, and Margaret Beaufort was his guest; Leland found ‘the chaumber "
    "wher King Henri VII was borne, in knowledge whereof a chymmeney is new made with the armes and badges of King Henri "
    "VII’; Clark described the room shown as the birthplace, at the east end of a tower on the north wall, as a small "
    "chamber 18 feet broad by 20 feet long, with a good east window, perhaps once the chapel; Jasper had the walls of Tenby made six feet broad, with a moat thirty feet wide (the patent dated 1 December "
    "1457); he took Denbigh at the end of 1460, retired to Pembroke to raise a new force, and fought at Mortimer’s Cross, "
    "where his father Owain was taken and beheaded; Harri was given into the keeping of William Herbert, made earl of "
    "Pembroke in 1468; after Tewkesbury, where Harri rode by Jasper’s side, they came to Pembroke, were besieged there by "
    "Morgan ap Thomas, rescued by his brother David with some two thousand country people ‘armed with hooks, and prongs, and "
    "glaives, and other rustic weapons’, and taken to Tenby, where the mayor Thomas White put them on a ship of his own and landed them in Brittany.",
    "Rhoddodd Harri VI iarllaeth Penfro i’w hanner brawd Siasbar Tudur; hyd hynny bu’r castell yn ‘farics mawr y gellid ei "
    "amddiffyn’, ond gwnaeth yr Iarll Siasbar ef yn gartref iddo, a bu Margaret Beaufort yn westai iddo; gwelodd Leland yr "
    "ystafell lle ganed y Brenin Harri VII, gyda simnai newydd yn dwyn ei arfbais a’i fathodynnau; disgrifiodd Clark yr ystafell a ddangosid fel man y geni, ym mhen dwyreiniol tŵr ar y mur gogleddol, fel siambr fach 18 troedfedd wrth 20, gyda ffenestr ddwyreiniol dda, capel efallai gynt; gwnaeth Siasbar furiau "
    "Dinbych-y-pysgod yn chwe throedfedd o led, gyda ffos ddeg troedfedd ar hugain (y freinlen ddyddiedig 1 Rhagfyr 1457); "
    "cipiodd Ddinbych ddiwedd 1460, dychwelodd i Benfro i godi llu newydd, ac ymladdodd ym Mortimer’s Cross, lle daliwyd ei "
    "dad Owain a’i ddienyddio; rhoddwyd Harri yng ngofal William Herbert, a wnaed yn iarll Penfro yn 1468; wedi Tewkesbury, "
    "lle marchogai Harri wrth ochr Siasbar, daethant i Benfro, lle gwarchaewyd hwy gan Forgan ap Tomas; achubwyd hwy gan ei "
    "frawd Dafydd gyda thua dwy fil o wŷr y wlad, a’u dwyn i Ddinbych-y-pysgod, lle rhoddodd y maer Thomas White hwy ar long "
    "o’i eiddo ei hun a’u glanio yn Llydaw."))
_laws("pb-laws-poyer42", "chapter XXIII, pp. 322–325", (
    "In the winter of 1642–43 John Poyer, mayor of Pembroke, put the town in a state of defence for Parliament; in 1595 "
    "the castle had been unroofed and dismantled, and Poyer, very probably partly from his own purse, made Pembroke "
    "‘impregnable to aught but famine’; Clarendon called him ‘a very diligent and stout officer’; he had been bailiff of "
    "Tenby in 1639, owned a ship, was a Presbyterian, and in 1645 gave a chalice each to the churches of St Mary and St "
    "Michael in Pembroke; Rowland Laugharne had served as a volunteer in the Netherlands in 1614; Rice Powell came from "
    "Ireland ‘to endeavour the relief … of his bleeding country’; in 1643–44 Pembroke was closely beset, a ship Poyer had "
    "fitted out at his own expense with eight guns to seek help was taken, and at last Captain Swanley in the Leopard and "
    "Captain Smith in the Swallow sailed into the Haven; Laugharne and Poyer went aboard the Swallow, and Laugharne, with "
    "some 150 borrowed seamen, took Stackpole and Trefloyne.",
    "Yng ngaeaf 1642–43 rhoddodd John Poyer, maer Penfro, y dref mewn cyflwr i’w hamddiffyn dros y Senedd; yn 1595 roedd y "
    "castell heb do ac wedi’i ddatgymalu, a gwnaeth Poyer, o’i boced ei hun yn rhannol yn ôl pob tebyg, Benfro yn ddiogel "
    "rhag popeth ond newyn; galwodd Clarendon ef yn swyddog diwyd a dewr iawn; bu’n feili Dinbych-y-pysgod yn 1639, roedd yn "
    "berchen llong, yn Bresbyteriad, ac yn 1645 rhoddodd gwpan cymun yr un i eglwysi’r Santes Fair a Sant Mihangel ym "
    "Mhenfro; bu Rowland Laugharne yn wirfoddolwr yn yr Iseldiroedd yn 1614; daeth Rice Powell o Iwerddon i geisio "
    "‘rhyddhau ei wlad waedlyd’; yn 1643–44 roedd Penfro dan warchae clòs, daliwyd llong a arfogodd Poyer ag wyth gwn ar ei "
    "gost ei hun i geisio cymorth, ac o’r diwedd hwyliodd y Capten Swanley yn y Leopard a’r Capten Smith yn y Swallow i "
    "mewn i’r Aber; aeth Laugharne a Poyer ar fwrdd y Swallow, a chipiodd Laugharne, gyda rhyw 150 o forwyr ar fenthyg, "
    "Ystagbwll a Threfloyne."))
_laws("pb-laws-1648", "chapter XXIV, pp. 333–338", (
    "Poyer was re-elected mayor of Pembroke for 1647–48; Parliament ordered the army of South Wales disbanded, keeping a few "
    "soldiers for Cardiff, Swansea, Carmarthen and Pembroke, and Poyer was superseded by Colonel Fleming; he held the castle "
    "with about 500 men; Fleming, in the town, summoned him to yield in twelve hours or be proclaimed a rebel; Poyer’s answer, "
    "dated Pembroke Castle, 13 March 1647 (old style), asked that the soldiers be paid part of their arrears with security "
    "for the rest, and that the £1,000 he had laid out be repaid: ‘This granted we are ready to surrender the Castle … if "
    "not we are resolved with the assistance of the Almighty to hold the Castle for the King & Parliament’; ‘we have "
    "bestowed our times to good purpose to be proclaimed traitors and rebels for demanding our own and no more’; ‘Our trust is not in the arm of flesh, but our hope standeth in the name of the Lord’; ‘I have no more but this as David spoke to Saul when he hunted after his life. The Lord be judge between us’; "
    "Laugharne’s men under Captain Addys joined him and drove Fleming out; ships from Bristol landed two companies at "
    "Pwllcrochan, which Poyer made leave the Haven; on 9 April he held a great review on Colby Moor and marched to "
    "Carmarthen; with Powell he went on to Lampeter, where many joined them, and routed Fleming near Llandeilo; Laugharne "
    "joined them, and after St Fagans, wounded, fell back with Poyer to Pembroke.",
    "Ail-etholwyd Poyer yn faer Penfro am 1647–48; gorchmynnodd y Senedd chwalu byddin De Cymru, gan gadw ychydig filwyr i "
    "Gaerdydd, Abertawe, Caerfyrddin a Phenfro, a rhoddwyd y Cyrnol Fleming yn lle Poyer; daliodd ef y castell gyda thua 500 "
    "o wŷr; galwodd Fleming, yn y dref, arno i ildio o fewn deuddeg awr neu gael ei gyhoeddi’n wrthryfelwr; gofynnodd ateb "
    "Poyer, o Gastell Penfro, 13 Mawrth 1647 (yr hen galendr), am dalu rhan o’r ôl-gyflog i’r milwyr gyda sicrwydd am y "
    "gweddill, ac am ad-dalu’r £1,000 a wariodd ef: os caniateid hynny, roeddent yn barod i ildio’r castell; os na, roeddent "
    "yn benderfynol, gyda chymorth yr Hollalluog, o’i ddal dros y Brenin a’r Senedd; nid yn y fraich o gnawd y mae eu hymddiried, meddai, ond yn enw’r Arglwydd; "
    "ac, fel y dywedodd Dafydd wrth Saul pan hela hwnnw am ei einioes, ‘barned yr Arglwydd rhyngom ni’; "
    "ymunodd gwŷr Laugharne dan y Capten "
    "Addys ag ef a gyrru Fleming allan; glaniodd llongau o Fryste ddau gwmni ym Mhwllcrochan, a gorfododd Poyer hwy i adael yr "
    "Aber; ar 9 Ebrill cynhaliodd adolygiad mawr ar Ros Colby a gorymdeithio i Gaerfyrddin; gyda Powell aeth ymlaen i "
    "Lanbedr Pont Steffan, lle ymunodd llawer, a gyrru Fleming ar ffo ger Llandeilo; ymunodd Laugharne â hwy, ac wedi Sain "
    "Ffagan, ac yntau wedi’i glwyfo, ciliodd gyda Poyer i Benfro."))
_laws("pb-laws-mayor", "chapters XXIII–XXIV, pp. 325, 332–335", (
    "Of Poyer Laws wrote, ‘yet for all that Poyer was a great man’; in 1644, soon after Tenby was taken, Carew Castle yielded "
    "to Poyer, the officers marching out with their swords; a letter of the time lists ‘Captain Poyer, Mayor of Pembroke’ "
    "among the gentlemen who, ‘mutually aiding and assisting each other in action and counsel’, had cleared the county by "
    "the first week of Lent; the Pembroke council book for 15 December 1647, under Poyer’s last mayoralty, orders the town’s "
    "customs on corn and goods to be levied, fines a Bristol man thirty shillings for the poor for raising the price of corn "
    "in the market, and sets a rate to pay for repairing the gaol, setting up the clock and repairing the shambles; on "
    "3 January 1648 the Commons voted, by 141 to 92, that the King should be laid aside, and the order to disband the army of "
    "South Wales followed.",
    "Am Poyer ysgrifennodd Laws, ‘er hynny i gyd roedd Poyer yn ddyn mawr’; yn 1644, yn fuan wedi cipio Dinbych-y-pysgod, "
    "ildiodd Castell Caerew i Poyer, a’r swyddogion yn gorymdeithio allan â’u cleddyfau; mae llythyr o’r cyfnod yn enwi’r "
    "‘Capten Poyer, Maer Penfro’ ymhlith y bonheddwyr a fu’n cynorthwyo’i gilydd mewn gweithred a chyngor nes clirio’r sir "
    "erbyn wythnos gyntaf y Grawys; mae llyfr cyngor Penfro am 15 Rhagfyr 1647, dan faeryddiaeth olaf Poyer, yn gorchymyn "
    "codi tollau’r dref ar ŷd a nwyddau, yn dirwyo gŵr o Fryste ddeg swllt ar hugain i’r tlodion am godi pris ŷd yn y "
    "farchnad, ac yn codi treth i dalu am drwsio’r carchar, gosod y cloc a thrwsio’r lladd-dy; ar 3 Ionawr 1648 pleidleisiodd "
    "Tŷ’r Cyffredin, o 141 i 92, i roi’r Brenin o’r neilltu, a dilynodd y gorchymyn i chwalu byddin De Cymru."))
_laws("pb-laws-rising", "chapter XXIV, pp. 336–339", (
    "When two companies of foot from Bristol landed near Pwllcrochan, Poyer sallied out with a hundred men and agreed that "
    "they should go back to their ships and leave the Haven; he soon had between 1,200 and 1,300 men under arms, ‘and the "
    "country was rising in his favour’, the Stradlings and other gentlemen joining him; Poyer and Powell went on to Lampeter "
    "with a body of English, Scots, Irish and Welsh, and a rhyme of the time ran ‘Hey diddle diddle, I heard a bird sing, / "
    "The Parliament soldiers are up for the King’; Poyer entrenched himself on a hill-top near Llandeilo Fawr, so strong "
    "that Horton feared to attack, and Fleming’s force was caught in an ambush in the town and cut in two; Horton fell back on "
    "Neath and then Brecon; Poyer said he feared neither Fairfax, Cromwell nor Ireton, but would fight it out to the last man, "
    "and that if Cromwell came he would be the first man to charge against the Ironsides; he marched through Carmarthen "
    "towards Cardiff to raise Glamorgan and Monmouth, and on 4 May, when Horton camped at St Fagans, Poyer’s men were at "
    "St Nicholas.",
    "Pan laniodd dau gwmni o wŷr traed o Fryste ger Pwllcrochan, aeth Poyer allan gyda chant o wŷr a chytuno y dylent fynd "
    "yn ôl i’w llongau a gadael yr Aber; cyn hir roedd ganddo rhwng 1,200 a 1,300 o wŷr dan arfau, a’r wlad yn codi o’i "
    "blaid, gyda’r Stradlingiaid a bonheddwyr eraill yn ymuno ag ef; aeth Poyer a Powell ymlaen i Lanbedr Pont Steffan gyda "
    "mintai o Saeson, Albanwyr, Gwyddelod a Chymry, ac âi rhigwm y cyfnod: ‘Hey diddle diddle, I heard a bird sing, / The "
    "Parliament soldiers are up for the King’; ymwreiddiodd Poyer ar ben bryn ger Llandeilo Fawr, mor gryf fel yr ofnai "
    "Horton ymosod, a daliwyd llu Fleming mewn rhagod yn y dref a’i dorri’n ddau; ciliodd Horton i Gastell-nedd ac yna i "
    "Aberhonddu; dywedodd Poyer nad ofnai na Fairfax, Cromwell nac Ireton, ond yr ymladdai hyd y gŵr olaf, ac os deuai "
    "Cromwell mai ef fyddai’r cyntaf i ruthro yn erbyn yr Ironsides; gorymdeithiodd drwy Gaerfyrddin tua Chaerdydd i godi "
    "Morgannwg a Mynwy, ac ar 4 Mai, pan wersyllodd Horton yn Sain Ffagan, roedd gwŷr Poyer yn Sain Nicolas."))
_laws("pb-laws-leaguer", "chapter XXIV, pp. 342–346", (
    "Cromwell came before Pembroke about 24 May 1648, camped near Underdown and, laid up with gout, lodged at Welston, where Fenton later heard of a quilt from Cromwell’s bed stained with ink he spilled writing a dispatch; his "
    "siege guns were held up by an accident at Berkeley and westerly gales, and until July he used two culverins, two "
    "demi-culverins and two drakes from the warship Lion; a storm of the town about 4 June failed because the ladders were "
    "too short; on 9 June he asked the Carmarthen committee for mortar shells and shot from the county’s iron furnaces, ‘that so if it be the will of God, the service being done, these poor wasted counties may be freed from the burden of the Army’; on "
    "the 13th he turned two guns on the town mills; the garrison, short of food, was put on half a pound of beef and half a "
    "pound of bread a day from 14 June, and hoped for a fleet from Prince Charles; when the hungry soldiers grumbled, Poyer told them that if relief had not come by Monday they might hang him, and in July, when 120 men laid down their arms, he and Laugharne promised that if relief did not come within four days the men might hang their leaders; water came from Morgan’s well in Monkton by "
    "a pipe and from a well in the Wogan; Cromwell wrote, ‘We can take away his water in two days by beating down a "
    "staircase, which goes into a cellar where he hath a well’, but the stair was never beaten down; another storm was "
    "beaten off with 23 of the attackers killed and four of the defenders; Cromwell called them ‘a very desperate enemy, "
    "… very many gentlemen of quality, and men thoroughly resolved’, who ‘have made some notable sallies’; early in July "
    "Laugharne’s horse drove a storming party back over the breach; the heavy guns came at last; Cromwell’s last offer was "
    "sent on 10 July at four in the afternoon (‘I expect your answer within these two hours’), and the town and castle "
    "surrendered next day on terms.",
    "Daeth Cromwell o flaen Penfro tua 24 Mai 1648, gwersyllodd ger Underdown ac, yn gaeth gan gymalwst, lletyodd yn "
    "Welston, lle clywodd Fenton yn ddiweddarach am gwrlid o wely Cromwell wedi’i staenio ag inc a gollodd wrth ysgrifennu adroddiad; daliwyd ei ynnau gwarchae yn ôl gan ddamwain yn Berkeley a gwyntoedd o’r gorllewin, a hyd fis Gorffennaf "
    "defnyddiodd ddau gylfrin, dau hanner cylfrin a dau ddrake o’r llong ryfel Lion; methodd ymosodiad ar y dref tua 4 "
    "Mehefin am fod yr ysgolion yn rhy fyr; ar 9 Mehefin gofynnodd i bwyllgor Caerfyrddin am sieliau morter ac ergydion o "
    "ffwrneisi haearn y sir, er mwyn rhyddhau’r siroedd tlawd o faich y fyddin; ar y 13eg trodd ddau wn ar felinau’r dref; rhoddwyd y garsiwn, yn brin o fwyd, ar hanner pwys o "
    "gig eidion a hanner pwys o fara’r dydd o 14 Mehefin, a gobeithient am lynges gan y Tywysog Siarl; pan gwynodd y milwyr newynog, dywedodd Poyer y caent ei grogi os na ddeuai help erbyn dydd Llun, ac ym mis Gorffennaf, pan osododd 120 o wŷr eu harfau i lawr, addawodd ef a Laugharne y caent grogi eu harweinwyr os na ddeuai help ymhen pedwar diwrnod; deuai dŵr o ffynnon "
    "Morgan ym Monkton drwy bibell ac o ffynnon yn y Wogan; ysgrifennodd Cromwell y gallai gymryd eu dŵr ymhen deuddydd drwy "
    "ddymchwel y grisiau i’r seler lle’r oedd y ffynnon, ond ni chwalwyd y grisiau erioed; curwyd ymosodiad arall yn ôl, a "
    "23 o’r ymosodwyr a phedwar o’r amddiffynwyr wedi’u lladd; galwodd Cromwell hwy’n elyn penderfynol iawn, ‘very many "
    "gentlemen of quality, and men thoroughly resolved’, a wnaeth ruthriadau nodedig; ddechrau Gorffennaf gyrrodd gwŷr meirch "
    "Laugharne fintai ymosod yn ôl dros y bwlch; daeth y gynnau mawr o’r diwedd; anfonwyd cynnig olaf Cromwell ar 10 "
    "Gorffennaf am bedwar y prynhawn (‘I expect your answer within these two hours’), ac ildiodd y dref a’r castell "
    "drannoeth ar amodau."))
_laws("pb-laws-after", "chapter XXIV, pp. 346–349", (
    "The terms of 11 July 1648: Laugharne, Poyer, Humphrey Mathews, William Bowen and David Poyer to yield to the mercy of "
    "Parliament; other named officers to go abroad for two years; other officers and gentlemen free to go home; private "
    "soldiers to have passes home without being stripped, and the sick and wounded cared for; the townspeople to be free "
    "from plunder and violence; Laws: ‘The defenders had fought with dogged desperation, and had they not been deserted by the Royalist party it seems possible Cromwell himself might have been baffled by their tactics’; ‘famine alone opened its gates, for Cromwell’s shot and shell glanced from the old "
    "limestone walls like hailstones’; the roof of the Barbican tower was split by gunpowder after the surrender, and a "
    "committee was named to pull down castles; about 16 July the Rev. Peregrine Phillips, vicar of Monkton, preached before "
    "the officers, having hidden his flour in the bolster of his bed during the siege, while a plucky servant-maid went on milking his cow under the shot; Cromwell left Colonel Horton in "
    "command and went north; many iron cannon balls, and stone shot made when ammunition ran short, have been found in "
    "Pembroke, Tenby, Carew and Lamphey, and some are kept in the Tenby museum.",
    "Amodau 11 Gorffennaf 1648: Laugharne, Poyer, Humphrey Mathews, William Bowen a David Poyer i ildio i drugaredd y "
    "Senedd; swyddogion eraill a enwyd i fynd dramor am ddwy flynedd; swyddogion a bonheddwyr eraill yn rhydd i fynd adref; "
    "y milwyr cyffredin i gael trwyddedau adref heb eu hysbeilio, a gofal i’r cleifion a’r clwyfedigion; pobl y dref i fod "
    "yn rhydd rhag ysbeilio a thrais; Laws: ymladdodd yr amddiffynwyr yn ddygn, a phe na baent wedi’u gadael gan y Brenhinwyr, efallai y byddai Cromwell ei hun wedi’i drechu; newyn yn unig a agorodd ei byrth, gan i ergydion Cromwell neidio oddi ar yr hen "
    "furiau calchfaen fel cenllysg; holltwyd to tŵr y Barbican â phowdr gwn wedi’r ildio, ac enwyd pwyllgor i dynnu cestyll "
    "i lawr; tua 16 Gorffennaf pregethodd y Parch. Peregrine Phillips, ficer Monkton, gerbron y swyddogion, ac yntau wedi "
    "cuddio’i flawd yng ngobennydd ei wely yn ystod y gwarchae, tra daliai morwyn ddewr i odro ei fuwch dan yr ergydion; gadawodd Cromwell y Cyrnol Horton wrth y llyw ac aeth tua’r "
    "gogledd; cafwyd llawer o beli canon haearn, a pheli carreg a wnaed pan aeth y bwledi’n brin, ym Mhenfro, "
    "Dinbych-y-pysgod, Caeriw a Llandyfái, ac mae rhai yn amgueddfa Dinbych-y-pysgod."))
_laws("pb-laws-lots", "chapter XXIV, pp. 349–350", (
    "Laugharne, Poyer and Powell were sent to the Tower and then to Windsor; in the spring of 1649 a court martial "
    "sentenced all three to death; on 16 April 1649 Poyer petitioned Parliament that he ‘was one of the first that appeared "
    "in armes in South Wales’ for Parliament, ‘did freely and of his own accord fortifie the Castle of Pembrock’, kept it "
    "against the king’s forces and did ‘for the space of five years several other good services’, and that the castle was "
    "surrendered ‘upon articles of mercy, which could not be mercy in taking away his life’; the three were told to cast "
    "lots, drawn by a child: two read ‘Life given of God’ and the blank fell to Poyer, who was shot in the Piazza, Covent "
    "Garden; Laws adds that David Poyer’s daughter married a Swansea glass-maker named Nash and was the mother of Richard "
    "‘Beau’ Nash, ‘King’ of Bath, and that R. Lewis, bishop of Llandaff in his day, descended from Poyer on the female side; Laugharne in time returned home.",
    "Anfonwyd Laugharne, Poyer a Powell i’r Tŵr ac yna i Windsor; yng ngwanwyn 1649 dedfrydodd llys milwrol y tri i farwolaeth; "
    "ar 16 Ebrill 1649 deisebodd Poyer y Senedd ei fod ymhlith y cyntaf i godi arfau yn Ne Cymru, iddo gadarnhau Castell "
    "Penfro o’i wirfodd, ei gadw rhag lluoedd y brenin a gwneud gwasanaeth da arall am bum mlynedd, ac i’r castell gael ei "
    "ildio ar amodau trugaredd, ‘which could not be mercy in taking away his life’; gorchmynnwyd i’r tri fwrw coelbren, a "
    "phlentyn yn eu tynnu: roedd ‘Life given of God’ ar ddau, a syrthiodd y papur gwag i Poyer, a saethwyd yn y Piazza, "
    "Covent Garden; ychwanega Laws i ferch David Poyer briodi gwneuthurwr gwydr o Abertawe o’r enw Nash, a bod yn fam i "
    "Richard ‘Beau’ Nash, ‘Brenin’ Caerfaddon, a bod R. Lewis, esgob Llandaf yn ei ddydd, yn disgyn o Poyer drwy ochr ei fam; dychwelodd Laugharne adref yn y man."))

_laws("pb-laws-1485", "chapter XVII: Cambria Triumphans", (
    "Fourteen years after they had sailed past Giltar Head in Thomas White’s ship, Henry and Jasper came back to Milford "
    "Haven; Rhys ap Thomas rode from Carew to meet them at Dale; Henry spoke to the Welshmen, who cheered him with cries of "
    "‘King Henry, King Henry’, and Jasper had his share: ‘Welcome Jasper, for thou hast taken good care of thy nephew,’ they "
    "cried, ‘a well earned compliment to the earl’.",
    "Bedair blynedd ar ddeg wedi iddynt hwylio heibio i Giltar ar long Thomas White, daeth Harri a Siasbar yn ôl i "
    "Aberdaugleddau; marchogodd Rhys ap Tomas o Gaeriw i’w cyfarfod yn Dale; siaradodd Harri â’r Cymry, a’i cymeradwyodd â "
    "bloeddiadau ‘King Henry, King Henry’, a chafodd Siasbar ei ran: ‘Croeso Siasbar, am iti ofalu’n dda am dy nai,’ "
    "gwaeddent, canmoliaeth haeddiannol i’r iarll."))
_laws("pb-laws-1487", "chapter XVIII", (
    "Henry VII made his uncle Jasper duke of Bedford, and the earldom and palatinate of Pembroke passed to the Crown; in "
    "1487, when Lord Lovell and Stafford raised a rebellion in the north, Rhys ap Thomas rode with five hundred horse to "
    "help the king, but before he came ‘peace had been restored by the politic leniency of Jasper Duke of Bedford’.",
    "Gwnaeth Harri VII ei ewythr Siasbar yn ddug Bedford, ac aeth iarllaeth a phalatiniaeth Penfro i’r Goron; yn 1487, pan "
    "gododd yr Arglwydd Lovell a Stafford wrthryfel yn y gogledd, marchogodd Rhys ap Tomas gyda phum cant o wŷr meirch i "
    "helpu’r brenin, ond cyn iddo gyrraedd roedd heddwch wedi’i adfer drwy dirionwch doeth Siasbar, dug Bedford."))

# ---------------------------------------------------------------- Lloyd, Gerald, Cooper
CITES["pb-lloyd-401"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 400–401", _LL_BY,
    ("Arnulf, a younger son of Earl Roger, was given Dyfed and fixed his capital at Pembroke, a name which ‘transfers to the "
     "Norman castle the ancient appellation of the surrounding district’; the first castle, entrusted to his chief follower "
     "Gerald of Windsor, ‘was hastily and roughly constructed in the form of a stockade, but it was erected on a position of "
     "great natural strength’, and so Pembroke ‘never fell, even temporarily, into the hands of the Welsh’.",
     "Rhoddwyd Dyfed i Arnulf, mab iau’r Iarll Roger, a gwnaeth Benfro’n brifddinas iddo, enw sy’n trosglwyddo i’r castell "
     "Normanaidd hen enw’r ardal o’i gwmpas; codwyd y castell cyntaf, a roddwyd yng ngofal ei brif ddilynwr Gerallt o Windsor, "
     "ar frys ac yn arw ar ffurf palis, ond ar safle cryf iawn o ran natur, ac felly ni syrthiodd Penfro erioed, hyd yn oed am "
     "ychydig, i ddwylo’r Cymry."), _LL)
CITES["pb-lloyd-418"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 417–418, with note 82", _LL_BY,
    ("In 1109 Owain ap Cadwgan, Nest’s second cousin, came by night to the castle of Cenarth Bychan, where she was staying "
     "with Gerald; Gerald escaped, and Owain carried Nest and her children to Ceredigion; she later used her influence to "
     "bring about the return of Gerald’s children to their father; note: the place of Cenarth Bychan is unknown, and "
     "Pembroke, Carew and Cilgerran have been suggested, Lloyd favouring Cilgerran.",
     "Yn 1109 daeth Owain ap Cadwgan, cyfyrder i Nest, liw nos i gastell Cenarth Bychan, lle’r arhosai hi gyda Gerallt; "
     "dihangodd Gerallt, a dug Owain Nest a’i phlant i Geredigion; yn ddiweddarach defnyddiodd hi ei dylanwad i sicrhau bod "
     "plant Gerallt yn dychwelyd at eu tad; nodyn: ni wyddys ble’r oedd Cenarth Bychan; awgrymwyd Penfro, Caeriw a Chilgerran, "
     "a Chilgerran sydd orau gan Lloyd."), _LL)
CITES["pb-lloyd-423"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 423–424, with note 70", _LL_BY,
    ("Gerald of Windsor held Pembroke for the king for the greater part of Henry I’s reign; Carew (Caeriw) was apparently "
     "the family seat, from which they took their name; their sons William and Maurice took their father’s place; William of "
     "Barry of Manorbier married Gerald’s daughter Angharad and was the father of Giraldus Cambrensis; note 70: Gerald is last "
     "mentioned in 1116.",
     "Daliodd Gerallt o Windsor Benfro dros y brenin am y rhan fwyaf o deyrnasiad Harri I; mae’n debyg mai Caeriw oedd "
     "cartref y teulu, a chymerasant eu henw ohono; daeth eu meibion William a Maurice yn lle eu tad; priododd William de "
     "Barri o Faenorbŷr Angharad ferch Gerallt, a bu’n dad i Gerallt Gymro; nodyn 70: sonnir am Gerallt am y tro olaf yn 1116."),
    _LL)
CITES["pb-lloyd-416"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 415–416", _LL_BY,
    ("After 1102 Henry I made Hywel ap Goronwy lord of Ystrad Tywi, Gower and Kidwelly; in 1106 he was put to death by the "
     "treachery of Gwgon ap Meurig, in whose house he was sleeping; Uchtryd ab Edwin became Cadwgan ap Bleddyn’s vassal, "
     "receiving from him Meirionnydd and Cyfeiliog on the condition that he would be faithful to his lord and help him "
     "against all his enemies, the first example of such a feudal bond in Welsh history; Hywel’s death removed ‘one possible "
     "rival to Cadwgan’, and in North Wales Cadwgan was ‘even more securely established’.",
     "Wedi 1102 gwnaeth Harri I Hywel ap Goronwy yn arglwydd Ystrad Tywi, Gŵyr a Chydweli; yn 1106 fe’i lladdwyd drwy frad "
     "Gwgon ap Meurig, yr oedd yn cysgu yn ei dŷ; daeth Uchdryd ab Edwin yn ŵr i Gadwgan ap Bleddyn, gan dderbyn ganddo "
     "Feirionnydd a Chyfeiliog ar yr amod y byddai’n ffyddlon i’w arglwydd ac yn ei helpu yn erbyn ei holl elynion, yr "
     "enghraifft gyntaf o rwymyn ffiwdal o’r fath yn hanes Cymru; gyda marw Hywel diflannodd un a allai fod yn "
     "wrthwynebydd i Gadwgan, ac yng Ngogledd Cymru roedd Cadwgan yn gadarnach fyth."), _LL)
CITES["pb-gerald-rhys"] = _s(
    "Gerald of Wales, Itinerary", "Gerallt Gymro, y Daith",
    "The Itinerary through Wales, book I, chapter 12: Of Penbroch (trans. Sir Richard Colt Hoare, Everyman edition)",
    ("Gerald of Wales", "Gerallt Gymro"),
    ("Pembroke is ‘the metropolis of Demetia’; the siege came ‘immediately on the death of Rhys son of Tewdwr, who a short time before had been slain … at "
     "Brecheinoc, leaving his son, Gruffydd, a child’; Gerald married Nest, ‘by whom he had an illustrious progeny of both "
     "sexes’, and by whose means the coast of South Wales was kept and ‘the walls of Ireland afterwards stormed’; Gerald of "
     "Windsor is also called Fitz-Walter, the son of Walter; Colt Hoare’s note: Wilfrid, named in Browne Willis’s list as the "
     "forty-seventh bishop of St Davids, died about 1116.",
     "Daeth y gwarchae yn union wedi marw Rhys ap Tewdwr, a laddwyd ychydig cynt ym Mrycheiniog, gan adael ei fab Gruffudd yn "
     "blentyn; priododd Gerallt Nest, a chawsant blant enwog o’r ddau ryw, a thrwyddynt hwy y cadwyd glannau De Cymru ac y "
     "torrwyd muriau Iwerddon wedyn; gelwir Gerallt o Windsor hefyd yn Fitz-Walter, mab Walter; nodyn Colt Hoare: bu "
     "farw Wilfrid, y seithfed esgob a deugain yn rhestr Browne Willis, tua 1116."),
    "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
CITES["pb-cooper-birth"] = _s(
    "Cooper, Margaret Beaufort", "Cooper, Margaret Beaufort",
    "Memoir of Margaret, Countess of Richmond and Derby, pp. 1–2 and 9–10, with notes", _COOP_BY,
    ("Margaret was born at Bletsoe, on 31 May 1443 by a breviary of Henry VI’s reign (1441 by other accounts); her father, John Beaufort, first duke of Somerset, was a grandson of John of Gaunt; her husband "
     "Edmund died on the morrow of All Souls, 1456; she then lived at Pembroke Castle, the property of her brother-in-law "
     "Jasper, and there on the feast of St Agnes the second (28 January) 1456–7 gave birth to her only son, Henry; the "
     "inquest at East Retford on 20 June found him ‘of the age of fifteen weeks and upwards’; Edmund was buried in the Grey "
     "Friars at Carmarthen and moved at the Dissolution to St Davids, to an altar tomb in the choir; in 1454 the earls of "
     "Richmond and Pembroke were part of the king’s household, each allowed a chaplain, two esquires, two yeomen and two "
     "chamberlains; Leland: ‘The Castel stondith hard by the Waul on a hard Rokke and is veri larg and strong, being doble "
     "wardid. In the utter Ward I saw the Chaumbre wher King Henri the VII was borne’, and ‘Henry was, as I hard, posthumus’.",
     "Ganed Margaret yn Bletsoe, ar 31 Mai 1443 yn ôl llyfr gwasanaeth o deyrnasiad Harri VI (1441 yn ôl eraill); roedd ei thad, John Beaufort, dug cyntaf Somerset, yn ŵyr i John o Gaunt; bu farw ei "
     "gŵr Edmwnd drannoeth Gŵyl yr Holl Eneidiau, 1456; wedyn bu’n byw yng Nghastell Penfro, eiddo ei brawd-yng-nghyfraith "
     "Siasbar, ac yno ar ail ŵyl Santes Agnes (28 Ionawr) 1456–7 ganed ei hunig fab, Harri; cafodd y cwest yn East Retford ar "
     "20 Mehefin ei fod yn bymtheg wythnos oed a mwy; claddwyd Edmwnd gyda’r Brodyr Llwydion yng Nghaerfyrddin a’i symud adeg "
     "y Diddymu i Dyddewi, i feddrod yng nghôr yr eglwys gadeiriol; yn 1454 roedd ieirll Richmond a Phenfro yn rhan o deulu’r brenin, a chaplan, dau ysgwier, dau iwmon a dau siambrlen yr un; Leland: saif y castell ar graig galed, yn fawr ac yn gryf, â dwy ward; yn y ward allanol gwelodd yr ystafell lle ganed "
     "y Brenin Harri VII."), _COOP)
CITES["pb-cooper-letter"] = _s(
    "Cooper, Margaret Beaufort", "Cooper, Margaret Beaufort",
    "Memoir of Margaret, Countess of Richmond and Derby, pp. 66–67, with p. 10 note 1", _COOP_BY,
    ("Margaret’s letter to her son the king, signed ‘Your humble servant, beadswoman and mother, Margaret R.’, ends: ‘At "
     "Calais town, this day of Saint Anne’s, that I did bring into this world my good and gracious prince, king and only "
     "beloved son’; Cooper shows that ‘Seint Annes’ here means the feast of St Agnes, 28 January, not St Anne’s day, which an article of 1784 and later writers wrongly took it to be.",
     "Mae llythyr Margaret at ei mab y brenin, a lofnododd ‘eich gwas gostyngedig, gweddïwraig a mam, Margaret R.’, yn "
     "gorffen: ‘yn nhref Calais, ar ddydd Santes Agnes, y dydd y dygais i’r byd fy nhywysog da a graslon, fy mrenin a’m hunig "
     "fab annwyl’; dengys Cooper mai gŵyl Santes Agnes, 28 Ionawr, a olygir, nid dydd Santes Anna, fel y tybiodd rhai awduron yn anghywir."), _COOP)

# ---------------------------------------------------------------- Evans, Wales and the Wars of the Roses (1915)
_ev("pb-evans-robin", "chapter I, pp. 10–11", (
    "Evans gives, as ‘interesting and suggestive’ though from a history to be used with caution, Ellis Griffith’s story: "
    "William ap Gruffudd, a chieftain of North Wales, threw his bard Robin Ddu into prison when Edmund Tudor died without a "
    "son, saying, ‘You made me believe that a scion of the House of Owen would one day restore us the crown of Britain’, but when it was known that a child was coming, Robin was set free and sent to Pembroke; ‘A son was born, and they "
    "called his name Owen, by which name young Henry Tudor was for many years known among the Welsh.’",
    "Mae Evans yn rhoi, fel stori ddiddorol ac awgrymog, er o hanes y dylid ei ddefnyddio’n ofalus, hanes Elis Gruffydd: "
    "taflodd Wiliam ap Gruffudd, uchelwr o Ogledd Cymru, ei fardd Robin Ddu i garchar pan fu farw Edmwnd Tudur heb fab, gan ddweud iddo ei arwain i gredu y byddai un o dŷ Owain yn adfer coron Prydain, ond "
    "pan ddeallwyd fod plentyn ar ddod, rhyddhawyd Robin a’i anfon i Benfro; ganed mab, a galwyd ef yn Owain, a than yr enw "
    "hwnnw yr adwaenai’r Cymry y Harri Tudur ifanc am flynyddoedd."))
_ev("pb-evans-jasper", "chapter V, pp. 91–96", (
    "On 28 January 1457 Margaret Beaufort gave birth to Henry Tudor; Edmund’s place was at once taken by Jasper; the Welsh poets ‘traversed the country frequently, and with great industry and ingenuity "
    "preached the fiery doctrine of nationality’, and ‘for the first time, though not for the last in the history of Wales, "
    "Welsh nationalism was used as a lever in the party politics of England’; ‘None "
    "showed more unselfish loyalty to the cause of the Crown, or greater resource in defending it. Sleepless in his "
    "devotion to his party for nearly thirty years’; ‘in an age of brutal passion he emerged with his fame untarnished by "
    "any deed of cruelty or wrong; while the affectionate care which he bestowed upon his fatherless nephew, Henry Tudor, "
    "throws into relief the hideous ferocity that surrounded him’; a political poem: ‘The Erle of Pembroke, curtys and "
    "ferce’; Lewis Glyn Cothi’s ode of about 1457–8 and other Welsh poems in Jasper’s praise; the Tudors made Pembroke their "
    "base, and Jasper saw how Pembroke and Tenby could link England with France, Ireland and Scotland; he gave Pembroke to "
    "the countess of Richmond and her son and made Tenby his own headquarters, raising its walls, and took the "
    "constableships of Carreg Cennen, Carmarthen and Aberystwyth.",
    "Ar 28 Ionawr 1457 ganed Harri Tudur i Margaret Beaufort; cymerodd Siasbar le Edmwnd ar unwaith; teithiai’r beirdd Cymraeg y wlad yn fynych gan bregethu athrawiaeth danbaid cenedligrwydd, ac am y tro cyntaf yn hanes Cymru defnyddiwyd cenedlaetholdeb Cymreig yn drosol yng ngwleidyddiaeth pleidiau Lloegr; ni ddangosodd neb "
    "deyrngarwch mwy anhunanol i achos y Goron na mwy o ddyfeisgarwch wrth ei amddiffyn, yn ddi-gwsg yn ei ffyddlondeb am "
    "bron ddeng mlynedd ar hugain; mewn oes o nwydau creulon daeth drwyddi heb i’w enw da gael ei staenio gan unrhyw "
    "weithred greulon neu gam, ac mae’r gofal cariadus a roddodd i’w nai di-dad Harri Tudur yn sefyll allan; cerdd "
    "wleidyddol: ‘The Erle of Pembroke, curtys and ferce’; awdl Lewys Glyn Cothi tua 1457–8 a cherddi Cymraeg eraill yn ei "
    "glod; gwnaeth y Tuduriaid Benfro’n ganolfan, a gwelodd Siasbar sut y gallai Penfro a Dinbych-y-pysgod gysylltu Lloegr â "
    "Ffrainc, Iwerddon a’r Alban; rhoddodd Benfro i iarlles Richmond a’i mab a gwneud Dinbych-y-pysgod yn bencadlys iddo’i "
    "hun, gan godi ei muriau, a chymerodd gwnstabliaeth Carreg Cennen, Caerfyrddin ac Aberystwyth."))
_ev("pb-evans-1461", "chapter VII, pp. 140–141", (
    "In September 1461 Herbert attacked Pembroke first, as the most formidable castle and the greatest prize, with the fleet "
    "sent to stop help coming by sea; it was held for Jasper by Sir John Skydmore and was ‘victualled, manned, and "
    "apparelled for a long time after’, but on 30 September Skydmore delivered it to Herbert ‘without any war or "
    "resistance’.",
    "Ym mis Medi 1461 ymosododd Herbert ar Benfro yn gyntaf, fel y castell mwyaf aruthrol a’r wobr fwyaf, gyda’r llynges "
    "wedi’i hanfon i rwystro cymorth dros y môr; fe’i daliwyd dros Siasbar gan Syr John Skydmore ac roedd ganddo fwyd, gwŷr "
    "ac offer am amser hir, ond ar 30 Medi rhoddodd Skydmore ef i Herbert heb ryfel na gwrthwynebiad."))
_ev("pb-evans-1468", "chapter VIII, p. 166", (
    "In 1468 Jasper landed and traversed North Wales as far as Denbigh; the people flocked to his standard, and he was able "
    "to hold sessions in the name of Henry VI; the poet Dafydd Llwyd foretold that ‘the brave, long-haired invader will come "
    "with a fleet’.",
    "Yn 1468 glaniodd Siasbar a theithio drwy Ogledd Cymru hyd at Ddinbych; heidiodd y bobl at ei faner, a gallodd gynnal "
    "sesiynau yn enw Harri VI; proffwydodd y bardd Dafydd Llwyd y deuai’r goresgynnwr dewr hirwallt gyda llynges."))
_ev("pb-evans-1471", "chapter IX, pp. 195–196, with note 1", (
    "From Chepstow Jasper fell back to Pembroke, where, it was said, Morgan ap Thomas besieged him ‘with ditch and trench’ "
    "until his brother David ap Thomas gathered a force and rescued him after eight days; Evans notes that the family had "
    "been steady supporters of Jasper; Jasper sailed from Tenby to Brittany with his nephew, and Duke Francis II would not "
    "give them up; note: Jasper gave bells to Llandaff Cathedral and to many churches in Glamorgan, among them Cardiff, "
    "Cowbridge, Aberdare, Llanilltud, St Fagans, Gelligaer and Llancarfan.",
    "O Gas-gwent ciliodd Siasbar i Benfro, lle, meddid, y gwarchaeodd Morgan ap Tomas arno â ffos a chlawdd nes i’w frawd "
    "Dafydd ap Tomas gasglu llu a’i achub wedi wyth diwrnod; noda Evans fod y teulu wedi cefnogi Siasbar yn gyson; hwyliodd "
    "Siasbar o Ddinbych-y-pysgod i Lydaw gyda’i nai, ac ni fynnai’r Dug Ffransis II eu rhoi i fyny; nodyn: rhoddodd Siasbar "
    "glychau i Eglwys Gadeiriol Llandaf ac i lawer o eglwysi Morgannwg, yn eu plith Caerdydd, y Bont-faen, Aberdâr, "
    "Llanilltud, Sain Ffagan, Gelligaer a Llancarfan."))
_ev("pb-evans-1485", "chapter X: Henry Tudor", (
    "Richard III made Richard Williams constable of Pembroke, Tenby, Manorbier, Haverfordwest and Cilgerran; Pembroke "
    "castle was made ready for defence and the woods around Narberth cut down for its fuel; Henry sailed from the mouth of "
    "the Seine on 1 August 1485 and came into Milford Haven on 7 August a little before sunset, landing at Dale; Evans thinks "
    "a party may have landed at Angle to move on Pembroke and Tenby.",
    "Gwnaeth Rhisiart III Richard Williams yn gwnstabl Penfro, Dinbych-y-pysgod, Maenorbŷr, Hwlffordd a Chilgerran; "
    "paratowyd castell Penfro i’w amddiffyn a thorri coed o gwmpas Arberth yn danwydd iddo; hwyliodd Harri o aber afon "
    "Seine ar 1 Awst 1485 a daeth i Aberdaugleddau ar 7 Awst ychydig cyn machlud, gan lanio yn Dale; tybia Evans y gallai "
    "mintai fod wedi glanio yn Angle i symud ar Benfro a Dinbych-y-pysgod."))

_ev("pb-evans-exile", "chapter X: Henry Tudor, pp. 212–219", (
    "Parliament in January 1484 attainted Henry and Jasper; Richard III offered the duke of Brittany the revenues of the "
    "exiles’ English estates if he kept them in ward; Richard’s proclamation of June 1485 named Jasper, the earl of Oxford "
    "and Sir Edward Woodville as having fled from Brittany to France and chosen Henry as their leader; Henry, with Jasper, "
    "John Morton and the earl of Oxford, sailed from the Seine on 1 August with a few ships and about 2,000 men under "
    "Philibert de Shaunde; after the landing Arnold Butler brought word that the people of Pembroke ‘were ready to support "
    "Jasper their earl’.",
    "Yn Ionawr 1484 dyfarnodd y Senedd Harri a Siasbar yn fradwyr; cynigiodd Rhisiart III i ddug Llydaw incwm stadau "
    "Seisnig yr alltudion pe cadwai hwy dan warchodaeth; enwodd cyhoeddiad Rhisiart ym Mehefin 1485 Siasbar, iarll Oxford a "
    "Syr Edward Woodville fel rhai a ffodd o Lydaw i Ffrainc a dewis Harri’n arweinydd; hwyliodd Harri, gyda Siasbar, John "
    "Morton ac iarll Oxford, o’r Seine ar 1 Awst gydag ychydig longau a thua 2,000 o wŷr dan Philibert de Shaunde; wedi’r "
    "glanio daeth Arnold Butler â’r newydd fod pobl Penfro yn barod i gefnogi Siasbar eu hiarll."))

# ---------------------------------------------------------------- Cadw and the Pembroke Castle Trust
CITES["pb-cadw-list"] = _s(
    "Cadw, listed building 6314", "Cadw, adeilad rhestredig 6314",
    "Pembroke Castle: full report for listed building 6314 (Grade I, 1951)", ("Cadw", "Cadw"),
    ("The earldom and county palatine of Pembroke was made in 1138 for Gilbert de Clare, followed in 1148 by his son Richard "
     "Strongbow, conqueror of Ireland; Henry II stopped at Pembroke on his way to and from Ireland, 1171–2; William Marshal "
     "and his sons William II, Richard, Gilbert and Walter held the earldom 1189–1245, the Great Keep and inner ward walls "
     "being of William’s time; William de Valence, earl to 1296, probably walled the outer ward and built the Great Gatehouse; "
     "Aymer de Valence died in 1324 and the earldom passed to Laurence Hastings; in the 14th century the earls were mostly "
     "absent, though the castle was repaired when attack from France was feared in 1377 and 1405; Humphrey, duke of "
     "Gloucester, held it from 1414; the castle was unroofed by 1600; the Barbican Tower was blown up in 1648–9 and restored "
     "in 1930, the outer ward towers slighted after 1648, and the Henry VII Tower, where Leland saw a fireplace with the "
     "Tudor arms, rebuilt in 1929; the Great Hall of about 1300 has fine traceried windows; Graded I as ‘one of the "
     "outstanding medieval castles of Britain’.",
     "Crëwyd iarllaeth a sir balatin Penfro yn 1138 i Gilbert de Clare, a’i fab Richard Strongbow, concwerwr Iwerddon, yn "
     "ei ddilyn yn 1148; arhosodd Harri II ym Mhenfro ar ei ffordd i Iwerddon ac yn ôl, 1171–2; daliodd William Marshal a’i "
     "feibion William II, Richard, Gilbert a Walter yr iarllaeth 1189–1245, a’r Gorthwr Mawr a muriau’r ward fewnol o oes "
     "William; mae’n debyg mai William de Valence, iarll hyd 1296, a gododd furiau’r ward allanol a’r Porthdy Mawr; bu farw "
     "Aymer de Valence yn 1324 ac aeth yr iarllaeth i Laurence Hastings; yn y 14eg ganrif roedd yr ieirll yn absennol gan "
     "mwyaf, ond trwsiwyd y castell pan ofnid ymosodiad o Ffrainc yn 1377 a 1405; daliodd Humphrey, dug Caerloyw, ef o 1414; "
     "roedd y castell heb do erbyn 1600; chwythwyd tŵr y Barbican i fyny yn 1648–9 a’i adfer yn 1930, difrodwyd tyrau’r ward "
     "allanol wedi 1648, ac ailgodwyd Tŵr Harri VII, lle gwelodd Leland le tân ag arfau’r Tuduriaid, yn 1929; mae ffenestri "
     "rhwyllog cain yn y Neuadd Fawr o tua 1300; Gradd I fel un o gestyll canoloesol rhagorol Prydain."), _CADW)
CITES["pb-trust-timeline"] = _s(
    "Pembroke Castle", "Castell Penfro", "Pembroke Castle’s Timeline", _TRUST_BY,
    ("1093: after Rhys ap Tewdwr, ‘the last Prince of South-West Wales’, was killed near Brecon, Roger de Montgomery swept "
     "into Pembroke and built an earth and timber castle on the site of the Inner Ward, which stood firm against the Welsh; "
     "Strongbow made the Norman hall a two-storey stone building and went from Pembroke to Ireland; William Marshal, who "
     "married Strongbow’s daughter Isabel de Clare in 1189, began the Great Keep in 1201; the de Valence family built the "
     "outer ward walls and towers and walled the town with three gates and a postern; Francis à Court bought off Owain "
     "Glyndŵr, ‘the great Welsh soldier, patriot and hero’; Jasper Tudor, given the castle in 1454, added a decorative oriel "
     "and probably had a private mansion house in the Outer Ward; in 1648, after a two-month siege, the towers of the south "
     "front had their outer faces blown out with gunpowder and parts of the town wall were pulled down; J. R. Cobb restored "
     "part of the castle in the 1880s, and Sir Ivor Philipps bought it in 1928.",
     "1093: wedi i Rys ap Tewdwr, tywysog olaf y De-orllewin, gael ei ladd ger Aberhonddu, rhuthrodd Roger de Montgomery i "
     "Benfro a chodi castell pridd a phren ar safle’r Ward Fewnol, a safodd yn gadarn rhag y Cymry; gwnaeth Strongbow y neuadd "
     "Normanaidd yn adeilad carreg deulawr ac aeth o Benfro i Iwerddon; dechreuodd William Marshal, a briododd Isabel de "
     "Clare, merch Strongbow, yn 1189, y Gorthwr Mawr yn 1201; cododd teulu de Valence furiau a thyrau’r ward allanol ac "
     "amgylchynu’r dref â muriau gyda thri phorth a phorth cefn; prynodd Francis à Court heddwch gan Owain Glyndŵr, ‘the "
     "great Welsh soldier, patriot and hero’; ychwanegodd Siasbar Tudur, a gafodd y castell yn 1454, ffenestr grog addurnol, "
     "ac mae’n debyg mai ei eiddo ef oedd plasty preifat yn y Ward Allanol; yn 1648, wedi gwarchae deufis, chwythwyd wynebau "
     "allanol tyrau’r ffrynt deheuol â phowdr gwn a thynnu rhannau o fur y dref i lawr; adferodd J. R. Cobb ran o’r castell "
     "yn yr 1880au, a phrynodd Syr Ivor Philipps ef yn 1928."),
    "https://pembrokecastle.co.uk/history/castle-timeline/")
CITES["pb-trust-henry"] = _s(
    "Pembroke Castle", "Castell Penfro", "Birthplace of Henry VII", _TRUST_BY,
    ("Henry VII, ‘Britain’s only Welsh King’, was born in Pembroke Castle on 28 January 1457; when Edmund died in 1456, "
     "Jasper took in his widow Margaret Beaufort, ‘only 12–14 years old at the time’; the Henry VII Tower over Westgate Hill "
     "was long held to be the place of the birth, but digging has found a Tudor mansion house at its foot, now thought more "
     "likely; the tower holds a film on Jasper Tudor, a tableau of the birth and a vaulted room used for weddings.",
     "Ganed Harri VII, ‘Britain’s only Welsh King’, yng Nghastell Penfro ar 28 Ionawr 1457; pan fu farw Edmwnd yn 1456, "
     "cymerodd Siasbar ei weddw Margaret Beaufort i mewn, a hithau ond rhwng 12 a 14 oed; credid ers tro mai Tŵr Harri VII "
     "uwchben Westgate Hill oedd man y geni, ond mae cloddio wedi dod o hyd i blasty Tuduraidd wrth ei droed, a ystyrir yn "
     "fwy tebygol bellach; yn y tŵr mae ffilm am Siasbar Tudur, golygfa o’r geni ac ystafell gladdgell ar gyfer priodasau."),
    "https://pembrokecastle.co.uk/history/birthplace-of-henry-vii/")
CITES["pb-trust-trust"] = _s(
    "Pembroke Castle", "Castell Penfro", "Pembroke Castle Trust", _TRUST_BY,
    ("For many years the castle lay in ruin under the Pryse family of Gogerddan, robbed for stone and painted by the "
     "Romantic artists; J. R. Cobb leased and restored part of it in the 1880s; Major-General Sir Ivor Philipps bought it in "
     "1928 and the restoration was complete by the Second World War; in 1969 his daughter, Mrs Basil Ramsden, put it into a "
     "private charitable trust with members of the family and of Pembroke town; an exhibition tells its story from Arnulf "
     "de Montgomery to today, with tableaux such as the birth of Henry VII; the castle is open all year.",
     "Am flynyddoedd bu’r castell yn adfail dan deulu Pryse Gogerddan, a phobl yn dwyn ei gerrig a’r arlunwyr Rhamantaidd yn "
     "ei baentio; prydlesodd J. R. Cobb ef ac adfer rhan ohono yn yr 1880au; prynodd yr Uwchfrigadydd Syr Ivor Philipps ef "
     "yn 1928 ac roedd yr adfer ar ben erbyn yr Ail Ryfel Byd; yn 1969 rhoddodd ei ferch, Mrs Basil Ramsden, ef mewn "
     "ymddiriedolaeth elusennol breifat gydag aelodau o’r teulu a thref Penfro; mae arddangosfa’n adrodd ei hanes o Arnulf "
     "de Montgomery hyd heddiw, gyda golygfeydd megis geni Harri VII; mae’r castell ar agor drwy’r flwyddyn."),
    "https://pembrokecastle.co.uk/history/pembroke-castle-trust/")


LONG["penfro"] = dict(
    en=[
        "Castell Penfro is the castle that was never taken by storm. It was raised in a hurry in 1093, held through the great Welsh rising that followed, rebuilt in stone by the greatest knight of his age, and in 1457 it saw the birth of Harri Tudur, the Welshman who became king. Its round keep still stands over the town like a crown.[[cite:pb-lloyd-401,g20-cadw-pembroke,pb-trust-henry]]",
        "|| Begun | 1093, by Arnulf of Montgomery[[cite:pb-lloyd-401,pb-trust-timeline]]",
        "|| Great Keep | Begun about 1201, finished about 1204[[cite:pb-trust-timeline,g20-cadw-pembroke]]",
        "|| Harri Tudur born | 28 January 1457[[cite:g31-dwb-henry7,pb-trust-henry]]",
        "|| Cromwell’s siege | Surrendered 11 July 1648[[cite:g20-cadw-pembroke]]",
        "|| Restored | 1880–83 and from 1928[[cite:g03-cadw-pembroke-castle]]",
        "## The head of the estuary",
        "The castle stands at the high western end of the ridge on which the old town is built, on the point of a cliff-girt promontory between two tidal inlets of Aberdaugleddau, Milford Haven.[[cite:pb-cadw-list,lp-penfro-coflein]] Finds of Roman coins suggest that people lived here long before any castle.[[cite:lp-penfro-coflein]]",
        "Gerald of Wales, who knew the place well, explained its name. The town, he wrote, stands ‘on an oblong rocky eminence, extending with two branches from Milford Haven, from whence it derived the name of Penbroch, which signifies the head of the æstuary’.[[cite:b3e-gerald-pembroke]] J. E. Lloyd put it another way: Penfro was the old Welsh name of the whole district around it, and the Normans gave it to their castle.[[cite:pb-lloyd-401]]",
        "## A stockade of stakes and turf",
        "The castle was born out of a Welsh tragedy. In 1093 Rhys ap Tewdwr, the last king of Deheubarth, was killed near Brecon, and the Normans poured into the south-west.[[cite:pb-trust-timeline,pb-gerald-rhys]] Earl Roger of Montgomery took Ceredigion, and Dyfed was given to his younger son Arnulf, who made Pembroke his capital.[[cite:pb-lloyd-401]]",
        "Arnulf’s castle was nothing like the one we see today. Gerald of Wales says that he ‘erected here a slender fortress with stakes and turf’, and left it in the care of Gerald of Windsor, ‘his constable and lieutenant-general, a worthy and discreet man’.[[cite:g04-gerald-pembroke]] Lloyd describes a stockade, built hastily and roughly, but on a site of great natural strength.[[cite:pb-lloyd-401]] It stood where the Inner Ward stands now.[[cite:pb-trust-timeline]]",
        "The Welsh did not wait long to strike back. In 1094 they rose across Wales, and at the end of that year they threw down every castle in Ceredigion and Dyfed except two, Pembroke and Rhyd-y-gors.[[cite:b3e-brut-1092]] From then on, the little stockade on the rock was the last Norman foothold in the west.",
        "## Gerald holds on, 1096",
        "In 1096 Uchtryd ab Edwin and Hywel ap Goronwy, with the war band of Cadwgan ap Bleddyn, came to Pembroke. They took all its cattle, ravaged the land around it, and went home with an immense booty.[[cite:b3e-brut-1094]] Lloyd thought the castle came close to falling, and that many stories of the castellan’s skill were told in later years.[[cite:b3e-lloyd-407]]",
        "The best of them comes from Gerald of Wales, who was the castellan’s own grandson. When fifteen knights slipped away by boat at night, Gerald gave their arms and lands to their squires. When food ran short, he had the last four hogs cut up and thrown down to the besiegers, to make them think the castle was well stocked. Then he had a letter under his seal dropped near the house of Wilfrid, bishop of St Davids, saying he would not need help from Earl Arnulf for four months. When the letter was read, the besiegers went home.[[cite:b3e-gerald-pembroke]]",
        "Lloyd called this failure to take Pembroke ‘a turning-point in the history of the South Welsh revolt’.[[cite:b3e-lloyd-407]] It is the one great siege the Welsh lords did not win in those years, and the whole story is told on its own page.",
        "-> battle-the-siege-of-pembroke.html | The siege of Pembroke, 1096",
        "## Gerald and Nest",
        "Gerald of Windsor knew that a castle alone would not hold Dyfed. About 1100 he married Nest, daughter of Rhys ap Tewdwr, the last king of Deheubarth, so that his family would have a Welsh claim to the land.[[cite:b3e-lloyd-415,pm-nest-dwb]] In Gerald of Wales’s words, Nest gave him ‘an illustrious progeny of both sexes’.[[cite:pb-gerald-rhys]]",
        "Arnulf of Montgomery lost his lands in 1102, and for a short time Pembroke passed to a knight named Saer. In 1105 Henry I gave the castle back to Gerald.[[cite:b3e-lloyd-415]] He held it for the king for most of that reign, and the family took its name from Carew, their seat close by.[[cite:pb-lloyd-423]]",
        "Through Nest the blood of Rhys ap Tewdwr ran in many of the great families of the south-west and of Ireland. Her daughter Angharad married William of Barry of Manorbier, and their son was Gerallt Gymro, Gerald of Wales, the writer who told the story of the siege.[[cite:pm-nest-dwb,pb-lloyd-423]]",
        "## The castle the Welsh never took",
        "Lloyd counted Pembroke’s fortune as unique among the castles of Wales: it ‘never fell, even temporarily, into the hands of the Welsh’.[[cite:pb-lloyd-401]] That is no small thing to say of a castle in Deheubarth, where the Welsh princes took and retook so many strongholds. Pembroke owed its luck to its rock, its two tidal inlets, and the sea road that could always bring help from England.[[cite:lp-penfro-coflein,pb-lloyd-401]]",
        "## Strongbow and Ireland",
        "In 1138 Pembroke was made an earldom and county palatine, with Gilbert de Clare as its first earl. His son Richard, called Strongbow, followed him in 1148, and Strongbow is remembered as the conqueror of Ireland.[[cite:pb-cadw-list]] It was from Pembroke that he sailed, and Henry II stopped here on his way to Ireland and back in 1171 and 1172.[[cite:pb-trust-timeline,pb-cadw-list]] Gerald of Wales saw a link with his own family here: by the sons of Nest, he wrote, ‘the walls of Ireland afterwards stormed’.[[cite:pb-gerald-rhys]]",
        "Strongbow is said to have rebuilt the first wooden hall as a stone building of two storeys.[[cite:pb-trust-timeline]] Cadw thinks the Norman Hall in the inner ward may be of the late twelfth century.[[cite:pb-cadw-list]]",
        "## William Marshal’s great keep",
        "Strongbow’s daughter and heir, Isabel de Clare, married William Marshal in 1189.[[cite:pb-trust-timeline,pb-cadw-list]] Marshal had served Henry II and his sons faithfully, and the hand of Isabel, the earldom of Pembroke and a great inheritance were his reward.[[cite:pb-laws-keep]] He and his sons held the earldom from 1189 to 1245, and in that time the greater part of the castle was built.[[cite:g20-cadw-pembroke]]",
        "His great work was the round keep, begun in 1201.[[cite:pb-trust-timeline]] It rises about 75 feet, is 60 feet across at its foot and 50 at its top, and is closed by a dome of stone. Inside there was a basement and three floors, and the first door was high up, on the first floor, reached by a drawbridge.[[cite:pb-laws-keep]] When the antiquary John Leland saw it in Henry VIII’s day he wrote that its top was ‘gathered into a rose of stone’.[[cite:pb-laws-keep]]",
        "Cadw counts it the finest keep in Britain.[[cite:g20-cadw-pembroke]] Builders across the south-west copied it, at Manorbier, Tenby, Llawhaden and Benton.[[cite:lp-penfro-coflein]] Marshal’s sons, William, Richard, Gilbert and Walter, built most of the rest of the inner ward after him.[[cite:pb-cadw-list]]",
        "## The Wogan",
        "Below the inner ward lies the Wogan, a great natural cavern that the builders walled in and made part of the castle.[[cite:lp-penfro-coflein]] Seen from the water to the north, its walled mouth looks like a great water-gate. A stair, half cut in the rock and half built, climbs from it to the Great Hall above, and there was once a well inside.[[cite:pb-laws-wogan,g20-cadw-pembroke]]",
        "The cave is far older than the castle. Small digs between 2021 and 2024 found the bones of mammoth, woolly rhinoceros, reindeer and wild horse, stone tools, and the bones of a hippopotamus from about 120,000 years ago. It is now counted one of the most important prehistoric archives in Britain, and a five-year dig has been funded to explore it.[[cite:g03-abdn-wogan]]",
        "## The earls of Pembroke",
        "After the last of Marshal’s sons died in 1245 the castle passed through his daughter Joan to William de Valence, half-brother of Henry III, who was earl until 1296.[[cite:pb-cadw-list]] The Valences walled the outer ward, built the Great Gatehouse and a new suite of rooms in the inner ward, and ringed the town with walls, three gates and a postern.[[cite:pb-trust-timeline,pb-cadw-list]]",
        "Aymer de Valence died in 1324 and the earldom went to the Hastings family. In the fourteenth century the earls were mostly away, and the castle was only repaired when an attack from France was feared, in 1377 and again in 1405.[[cite:pb-cadw-list]]",
        "That second fear came with Owain Glyndŵr’s war. French troops landed in the Haven in 1405, and Glyndŵr’s army was at Tenby. Francis à Court, lord of Pembroke, chose not to fight: he made a treaty with Owain and raised a sum of money to buy peace from him.[[cite:g75-laws-glyndwr,pb-trust-timeline]]",
        "## The Tudors at Pembroke",
        "In the 1450s Henry VI gave Pembroke and its earldom to his half-brother Jasper Tudor, Siasbar Tudur, son of Owain Tudur of Penmynydd.[[cite:g20-cadw-pembroke,pl-pembroke-henry]] Till then the earls had used the castle only for short stays. Jasper made it his home.[[cite:pb-laws-jasper]] He added a fine oriel window, and a private mansion house in the outer ward was probably his.[[cite:pb-trust-timeline]]",
        "When his brother Edmund died in November 1456, Jasper took in Edmund’s young widow, Margaret Beaufort.[[cite:pb-trust-henry,g20-dwb-edmund]] Here, on 28 January 1457, she gave birth to a son, Harri Tudur.[[cite:g31-dwb-henry7]] About eighty years later Leland was shown ‘the chaumber wher King Henri VII was borne’, with a new chimney-piece bearing the king’s arms and badges.[[cite:pb-laws-jasper]] The tower long pointed out as the place is now called the Henry VII Tower, though digging has found a Tudor mansion at its foot that may be the real birthplace.[[cite:pb-trust-henry]]",
        "-> event-harri-tudur-is-born.html | Harri Tudur is born, 1457",
        "The boy grew up here under his uncle’s care.[[cite:g31-dwb-henry7]] When the Yorkists won the crown, Pembroke was handed over to William Herbert on 30 September 1461, and Harri passed into Herbert’s keeping.[[cite:pb-evans-1461,g20-dwb-herbert]] In 1471, after Tewkesbury, Jasper and Harri came back to Pembroke and were shut in by a siege. David ap Thomas raised the country people, freed them, and brought them to Tenby, where the mayor put them on his own ship for Brittany.[[cite:pb-laws-jasper,pb-evans-1471]]",
        "Fourteen years later Harri came home. He landed at Dale on 7 August 1485, marched through Wales, and won the crown at Bosworth.[[cite:pt-harri-dwb]] ‘It was now felt that Wales had recovered her old independence,’ wrote the Dictionary of Welsh Biography, ‘as foreordained in the vaticinations of the bards’.[[cite:g31-dwb-henry7]] The castle on the rock had given Wales a king.",
        "-> person-jasper-tudor.html | Jasper Tudor, earl of Pembroke",
        "## Poyer’s castle",
        "By 1595 the castle had lost its roofs.[[cite:pb-laws-poyer42,pb-cadw-list]] When the Civil War came in 1642, John Poyer, the mayor, put it back in a state of defence for Parliament, very likely partly at his own cost, and made it, in Laws’s words, ‘impregnable to aught but famine’.[[cite:pb-laws-poyer42]] Held for Parliament through the whole of the first war, it never fell.[[cite:cw-dwb-poyer,pb-cadw-list]]",
        "In 1643 and 1644 the whole county was held for the king, and Pembroke was closely beset. Poyer fitted out a ship of eight guns at his own expense to go for help, and it was taken. At last two of Parliament’s ships, the Leopard and the Swallow, sailed into the Haven. Poyer and Rowland Laugharne went aboard, and with a hundred and fifty borrowed seamen Laugharne went out and took Stackpole and Trefloyne. The little town on the rock had held out against a whole county.[[cite:pb-laws-poyer42]]",
        "-> person-john-poyer.html | John Poyer, mayor of Pembroke",
        "In 1648, when Parliament ordered the soldiers of South Wales home without their pay, Poyer and Rowland Laugharne declared for the king.[[cite:pb-cadw-list,pb-laws-1648]] Oliver Cromwell came in person. For seven weeks he could not break in: his shot, Laws wrote, ‘glanced from the old limestone walls like hailstones’. Hunger did what the guns could not, and the castle surrendered on 11 July 1648.[[cite:pb-laws-after,g20-cadw-pembroke]]",
        "-> battle-the-siege-of-pembroke-1648.html | Cromwell’s siege of Pembroke, 1648",
        "Cromwell made sure it would not hold out again. Charges of gunpowder were set in the towers of the south front and blew out their outer faces, and parts of the town wall were pulled down.[[cite:pb-trust-timeline]] The Barbican Tower was blown up and the outer ward towers were slighted.[[cite:pb-cadw-list]]",
        "## Ruin and rebirth",
        "For more than two centuries the castle lay in ruin under the Pryse family of Gogerddan. Local people took its stones, and the Romantic painters came to paint it.[[cite:pb-trust-trust]] In 1880–83 the antiquary J. R. Cobb leased it and restored part of it.[[cite:g03-cadw-pembroke-castle,pb-trust-trust]]",
        "The great rebirth began in 1928, when Major-General Sir Ivor Philipps bought the ruins.[[cite:g20-cadw-pembroke]] The keep was restored in 1928–30, the Henry VII Tower and Westgate Tower rebuilt in 1929–31, and the Barbican Tower in 1930.[[cite:pb-cadw-list]] By the Second World War the work was done.[[cite:pb-trust-trust]] In 1969 his daughter, Mrs Basil Ramsden, gave the castle into a charitable trust run by the family and the people of Pembroke, which cares for it still.[[cite:pb-trust-trust]]",
        "## Visiting today",
        "Castell Penfro has been listed Grade I since 1951 as ‘one of the outstanding medieval castles of Britain’.[[cite:pb-cadw-list]] It is open all year.[[cite:pb-trust-trust]] There are free guided tours every day.[[cite:pl-pembroke-henry]]",
        "You can climb the stair inside Marshal’s keep to the dome, go down the rock-cut steps from the Great Hall into the Wogan, and stand in the Henry VII Tower, where a tableau shows the birth of the king and a film tells the life of Jasper Tudor.[[cite:pb-laws-keep,g20-cadw-pembroke,pb-trust-henry]] Below the walls the Mill Pond fills the old tidal inlet, and across the water stands Monkton, where Arnulf founded a priory in 1098.[[cite:g72-monastic-pembroke]]",
        "## More on Pembroke Castle",
        "-> battle-the-siege-of-pembroke.html | Gerald of Windsor and the siege of 1096",
        "-> event-harri-tudur-is-born.html | Harri Tudur is born at Pembroke, 1457",
        "-> person-jasper-tudor.html | Jasper Tudor, the earl who made a Welshman king",
        "-> battle-the-siege-of-pembroke-1648.html | Cromwell before Pembroke, 1648",
        "-> person-john-poyer.html | John Poyer, the mayor who held Pembroke",
        "-> town-pembroke.html | The town of Pembroke",
    ],
    cy=[
        "Castell Penfro yw’r castell na chipiwyd erioed drwy ymosodiad. Fe’i codwyd ar frys yn 1093, fe’i daliwyd drwy’r gwrthryfel Cymreig mawr a ddilynodd, fe’i hailgodwyd mewn carreg gan farchog mwyaf ei oes, ac yn 1457 gwelodd eni Harri Tudur, y Cymro a ddaeth yn frenin. Mae ei orthwr crwn yn dal i sefyll uwchben y dref fel coron.[[cite:pb-lloyd-401,g20-cadw-pembroke,pb-trust-henry]]",
        "|| Dechreuwyd | 1093, gan Arnulf de Montgomery[[cite:pb-lloyd-401,pb-trust-timeline]]",
        "|| Y Gorthwr Mawr | Dechreuwyd tua 1201, gorffennwyd tua 1204[[cite:pb-trust-timeline,g20-cadw-pembroke]]",
        "|| Geni Harri Tudur | 28 Ionawr 1457[[cite:g31-dwb-henry7,pb-trust-henry]]",
        "|| Gwarchae Cromwell | Ildiodd 11 Gorffennaf 1648[[cite:g20-cadw-pembroke]]",
        "|| Adferwyd | 1880–83 ac o 1928 ymlaen[[cite:g03-cadw-pembroke-castle]]",
        "## Pen yr aber",
        "Saif y castell ym mhen uchaf gorllewinol y grib y codwyd yr hen dref arni, ar flaen penrhyn â chlogwyni rhwng dwy gilfach lanw o Aberdaugleddau.[[cite:pb-cadw-list,lp-penfro-coflein]] Mae darnau arian Rhufeinig a gafwyd yma yn awgrymu bod pobl yn byw yma ymhell cyn unrhyw gastell.[[cite:lp-penfro-coflein]]",
        "Esboniodd Gerallt Gymro, a adwaenai’r lle’n dda, ei enw. Mae’r dref, meddai, yn sefyll ar godiad creigiog hirgul sy’n ymestyn â dwy gangen o Aberdaugleddau, ac oddi yno y cafodd yr enw Penbroch, sef pen yr aber.[[cite:b3e-gerald-pembroke]] Dywedodd J. E. Lloyd yr un peth mewn ffordd arall: Penfro oedd hen enw Cymraeg yr holl ardal o’i chwmpas, a rhoddodd y Normaniaid yr enw i’w castell.[[cite:pb-lloyd-401]]",
        "## Palis o bolion a thywyrch",
        "Ganed y castell o drychineb i Gymru. Yn 1093 lladdwyd Rhys ap Tewdwr, brenin olaf Deheubarth, ger Aberhonddu, a llifodd y Normaniaid i’r de-orllewin.[[cite:pb-trust-timeline,pb-gerald-rhys]] Cipiodd yr Iarll Roger de Montgomery Geredigion, a rhoddwyd Dyfed i’w fab iau Arnulf, a wnaeth Benfro’n brifddinas iddo.[[cite:pb-lloyd-401]]",
        "Nid oedd castell Arnulf yn debyg i’r un a welwn heddiw. Dywed Gerallt Gymro iddo godi yma ‘gaer fain o bolion a thywyrch’, a’i gadael yng ngofal Gerallt o Windsor, ei gwnstabl a’i raglaw, ‘gŵr teilwng a doeth’.[[cite:g04-gerald-pembroke]] Mae Lloyd yn disgrifio palis a godwyd ar frys ac yn arw, ond ar safle cryf iawn o ran natur.[[cite:pb-lloyd-401]] Safai lle mae’r Ward Fewnol heddiw.[[cite:pb-trust-timeline]]",
        "Ni fu’r Cymry’n hir cyn taro’n ôl. Yn 1094 codasant ar draws Cymru, ac ar ddiwedd y flwyddyn honno bwriasant i lawr bob castell yng Ngheredigion a Dyfed ond dau, Penfro a Rhyd-y-gors.[[cite:b3e-brut-1092]] O hynny ymlaen, y palis bach ar y graig oedd troedle olaf y Normaniaid yn y gorllewin.",
        "## Gerallt yn dal ei dir, 1096",
        "Yn 1096 daeth Uchdryd ab Edwin a Hywel ap Goronwy, gyda theulu Cadwgan ap Bleddyn, i Benfro. Cymerasant ei holl wartheg, anrheithio’r tir o’i gwmpas, a mynd adref ag ysbail enfawr.[[cite:b3e-brut-1094]] Credai Lloyd i’r castell ddod yn agos at syrthio, ac i lawer o storïau am fedr y castellydd gael eu hadrodd yn y blynyddoedd wedyn.[[cite:b3e-lloyd-407]]",
        "Daw’r orau ohonynt gan Gerallt Gymro, ŵyr y castellydd ei hun. Pan ddihangodd pymtheg marchog mewn cwch liw nos, rhoddodd Gerallt eu harfau a’u tiroedd i’w hysgwieriaid. Pan aeth y bwyd yn brin, torrodd y pedwar mochyn olaf yn ddarnau a’u taflu i lawr at y gwarchaewyr, i wneud iddynt feddwl fod digon yn y castell. Yna gollyngodd lythyr dan ei sêl ger tŷ Wilfrid, esgob Tyddewi, yn dweud na fyddai angen help gan yr Iarll Arnulf am bedwar mis. Pan ddarllenwyd y llythyr, aeth y gwarchaewyr adref.[[cite:b3e-gerald-pembroke]]",
        "Galwodd Lloyd y methiant hwn i gipio Penfro yn drobwynt yn hanes gwrthryfel y De.[[cite:b3e-lloyd-407]] Dyma’r un gwarchae mawr na enillodd arglwyddi Cymru yn y blynyddoedd hynny, ac adroddir yr hanes llawn ar ei dudalen ei hun.",
        "-> battle-the-siege-of-pembroke.html | Gwarchae Penfro, 1096",
        "## Gerallt a Nest",
        "Gwyddai Gerallt o Windsor na fyddai castell ar ei ben ei hun yn dal Dyfed. Tua 1100 priododd Nest, merch Rhys ap Tewdwr, brenin olaf Deheubarth, er mwyn i’w deulu gael hawl Gymreig i’r tir.[[cite:b3e-lloyd-415,pm-nest-dwb]] Yng ngeiriau Gerallt Gymro, rhoddodd Nest iddo blant enwog o’r ddau ryw.[[cite:pb-gerald-rhys]]",
        "Collodd Arnulf de Montgomery ei diroedd yn 1102, ac am gyfnod byr aeth Penfro i farchog o’r enw Saer. Yn 1105 rhoddodd Harri I y castell yn ôl i Gerallt.[[cite:b3e-lloyd-415]] Daliodd ef dros y brenin am y rhan fwyaf o’r teyrnasiad hwnnw, a chymerodd y teulu ei enw o Gaeriw, eu cartref gerllaw.[[cite:pb-lloyd-423]]",
        "Drwy Nest rhedai gwaed Rhys ap Tewdwr yn llawer o deuluoedd mawr y de-orllewin ac Iwerddon. Priododd ei merch Angharad William de Barri o Faenorbŷr, a’u mab hwy oedd Gerallt Gymro, yr awdur a adroddodd hanes y gwarchae.[[cite:pm-nest-dwb,pb-lloyd-423]]",
        "## Y castell na chipiodd y Cymry erioed",
        "Roedd ffawd Penfro yn unigryw ymhlith cestyll Cymru, ym marn Lloyd: ni syrthiodd erioed, hyd yn oed am ychydig, i ddwylo’r Cymry.[[cite:pb-lloyd-401]] Nid peth bach yw dweud hynny am gastell yn Neheubarth, lle cipiodd ac ailgipiodd tywysogion Cymru gynifer o gadarnleoedd. Roedd lwc Penfro i’w briodoli i’w graig, ei dwy gilfach lanw, a ffordd y môr a allai bob amser ddod â help o Loegr.[[cite:lp-penfro-coflein,pb-lloyd-401]]",
        "## Strongbow ac Iwerddon",
        "Yn 1138 gwnaed Penfro’n iarllaeth ac yn sir balatin, gyda Gilbert de Clare yn iarll cyntaf. Dilynwyd ef yn 1148 gan ei fab Richard, a elwid Strongbow, a chofir am Strongbow fel concwerwr Iwerddon.[[cite:pb-cadw-list]] O Benfro yr hwyliodd, ac arhosodd Harri II yma ar ei ffordd i Iwerddon ac yn ôl yn 1171 a 1172.[[cite:pb-trust-timeline,pb-cadw-list]] Gwelai Gerallt Gymro gysylltiad â’i deulu ei hun yma: drwy feibion Nest, meddai, y torrwyd muriau Iwerddon wedyn.[[cite:pb-gerald-rhys]]",
        "Dywedir i Strongbow ailgodi’r neuadd bren gyntaf yn adeilad carreg deulawr.[[cite:pb-trust-timeline]] Cred Cadw y gall y Neuadd Normanaidd yn y ward fewnol berthyn i ddiwedd y ddeuddegfed ganrif.[[cite:pb-cadw-list]]",
        "## Gorthwr mawr William Marshal",
        "Priododd merch ac aeres Strongbow, Isabel de Clare, William Marshal yn 1189.[[cite:pb-trust-timeline,pb-cadw-list]] Bu Marshal yn was ffyddlon i Harri II a’i feibion, a llaw Isabel, iarllaeth Penfro ac etifeddiaeth fawr oedd ei wobr.[[cite:pb-laws-keep]] Daliodd ef a’i feibion yr iarllaeth o 1189 hyd 1245, ac yn y cyfnod hwnnw y codwyd y rhan fwyaf o’r castell.[[cite:g20-cadw-pembroke]]",
        "Ei waith mawr oedd y gorthwr crwn, a ddechreuwyd yn 1201.[[cite:pb-trust-timeline]] Mae’n codi tua 75 troedfedd, yn 60 troedfedd ar draws wrth ei droed a 50 ar ei ben, ac wedi’i gau gan gromen garreg. Y tu mewn roedd seler a thri llawr, ac roedd y drws cyntaf yn uchel, ar y llawr cyntaf, a phont godi’n arwain ato.[[cite:pb-laws-keep]] Pan welodd yr hynafiaethydd John Leland ef yn nyddiau Harri VIII ysgrifennodd fod ei ben wedi’i gasglu’n ‘rhosyn o garreg’.[[cite:pb-laws-keep]]",
        "Mae Cadw yn ei gyfrif y gorthwr gorau ym Mhrydain.[[cite:g20-cadw-pembroke]] Copïwyd ef gan adeiladwyr ar draws y de-orllewin, ym Maenorbŷr, Dinbych-y-pysgod, Llanhuadain a Benton.[[cite:lp-penfro-coflein]] Cododd meibion Marshal, William, Richard, Gilbert a Walter, y rhan fwyaf o weddill y ward fewnol ar ei ôl.[[cite:pb-cadw-list]]",
        "## Y Wogan",
        "O dan y ward fewnol mae’r Wogan, ogof naturiol fawr a gaewyd â mur gan yr adeiladwyr a’i gwneud yn rhan o’r castell.[[cite:lp-penfro-coflein]] O’r dŵr i’r gogledd, mae ei cheg gaeedig yn edrych fel porth dŵr mawr. Mae grisiau, hanner wedi’u torri yn y graig a hanner wedi’u codi, yn dringo ohoni i’r Neuadd Fawr uwchben, a bu ffynnon y tu mewn gynt.[[cite:pb-laws-wogan,g20-cadw-pembroke]]",
        "Mae’r ogof yn llawer hŷn na’r castell. Rhwng 2021 a 2024 cafodd cloddio bach esgyrn mamoth, rhinoseros gwlanog, carw Llychlyn a cheffyl gwyllt, offer carreg, ac esgyrn hipopotamws o tua 120,000 o flynyddoedd yn ôl. Fe’i cyfrifir bellach yn un o archifau cynhanesyddol pwysicaf Prydain, ac mae arian ar gael i gloddio yno am bum mlynedd.[[cite:g03-abdn-wogan]]",
        "## Ieirll Penfro",
        "Wedi i’r olaf o feibion Marshal farw yn 1245 aeth y castell drwy ei ferch Joan i William de Valence, hanner brawd Harri III, a fu’n iarll hyd 1296.[[cite:pb-cadw-list]] Cododd teulu de Valence furiau’r ward allanol, y Porthdy Mawr a chyfres newydd o ystafelloedd yn y ward fewnol, ac amgylchynu’r dref â muriau, tri phorth a phorth cefn.[[cite:pb-trust-timeline,pb-cadw-list]]",
        "Bu farw Aymer de Valence yn 1324 ac aeth yr iarllaeth i deulu Hastings. Yn y bedwaredd ganrif ar ddeg roedd yr ieirll i ffwrdd gan mwyaf, ac ni thrwsiwyd y castell ond pan ofnid ymosodiad o Ffrainc, yn 1377 ac eto yn 1405.[[cite:pb-cadw-list]]",
        "Daeth yr ail ofn hwnnw gyda rhyfel Owain Glyndŵr. Glaniodd milwyr Ffrainc yn yr Aber yn 1405, ac roedd byddin Glyndŵr yn Ninbych-y-pysgod. Dewisodd Francis à Court, arglwydd Penfro, beidio ag ymladd: gwnaeth gytundeb ag Owain a chasglu swm o arian i brynu heddwch ganddo.[[cite:g75-laws-glyndwr,pb-trust-timeline]]",
        "## Y Tuduriaid ym Mhenfro",
        "Yn yr 1450au rhoddodd Harri VI Benfro a’i iarllaeth i’w hanner brawd Siasbar Tudur, mab Owain Tudur o Benmynydd.[[cite:g20-cadw-pembroke,pl-pembroke-henry]] Hyd hynny dim ond am arosiadau byr y defnyddiai’r ieirll y castell. Gwnaeth Siasbar ef yn gartref iddo.[[cite:pb-laws-jasper]] Ychwanegodd ffenestr grog hardd, ac mae’n debyg mai ei eiddo ef oedd plasty preifat yn y ward allanol.[[cite:pb-trust-timeline]]",
        "Pan fu farw ei frawd Edmwnd ym mis Tachwedd 1456, cymerodd Siasbar weddw ifanc Edmwnd, Margaret Beaufort, i mewn.[[cite:pb-trust-henry,g20-dwb-edmund]] Yma, ar 28 Ionawr 1457, ganed mab iddi, Harri Tudur.[[cite:g31-dwb-henry7]] Tua phedwar ugain mlynedd yn ddiweddarach dangoswyd i Leland yr ystafell lle ganed y Brenin Harri VII, gyda simnai newydd yn dwyn arfau a bathodynnau’r brenin.[[cite:pb-laws-jasper]] Gelwir y tŵr a ddangoswyd ers tro fel y fan yn Dŵr Harri VII, er bod cloddio wedi dod o hyd i blasty Tuduraidd wrth ei droed a allai fod yn wir fan y geni.[[cite:pb-trust-henry]]",
        "-> event-harri-tudur-is-born.html | Geni Harri Tudur, 1457",
        "Tyfodd y bachgen yma dan ofal ei ewythr.[[cite:g31-dwb-henry7]] Pan enillodd yr Iorciaid y goron, ildiwyd Penfro i William Herbert ar 30 Medi 1461, ac aeth Harri i ofal Herbert.[[cite:pb-evans-1461,g20-dwb-herbert]] Yn 1471, wedi Tewkesbury, daeth Siasbar a Harri yn ôl i Benfro a chael eu cau i mewn gan warchae. Cododd Dafydd ap Tomas wŷr y wlad, eu rhyddhau, a’u dwyn i Ddinbych-y-pysgod, lle rhoddodd y maer hwy ar ei long ei hun i Lydaw.[[cite:pb-laws-jasper,pb-evans-1471]]",
        "Bedair blynedd ar ddeg yn ddiweddarach daeth Harri adref. Glaniodd yn Dale ar 7 Awst 1485, gorymdeithio drwy Gymru, ac ennill y goron ym Mosworth.[[cite:pt-harri-dwb]] Teimlid yn awr, meddai’r Bywgraffiadur Cymreig, fod Cymru wedi adennill ei hen annibyniaeth, fel y rhagfynegodd y beirdd.[[cite:g31-dwb-henry7]] Roedd y castell ar y graig wedi rhoi brenin i Gymru.",
        "-> person-jasper-tudor.html | Siasbar Tudur, iarll Penfro",
        "## Castell Poyer",
        "Erbyn 1595 roedd y castell wedi colli ei doeau.[[cite:pb-laws-poyer42,pb-cadw-list]] Pan ddaeth y Rhyfel Cartref yn 1642, rhoddodd John Poyer, y maer, ef mewn cyflwr i’w amddiffyn eto dros y Senedd, yn rhannol ar ei gost ei hun yn ôl pob tebyg, a’i wneud, yng ngeiriau Laws, yn ddiogel rhag popeth ond newyn.[[cite:pb-laws-poyer42]] Fe’i daliwyd dros y Senedd drwy’r rhyfel cyntaf i gyd, ac ni syrthiodd.[[cite:cw-dwb-poyer,pb-cadw-list]]",
        "Yn 1643 a 1644 roedd y sir gyfan yn cael ei dal dros y brenin, ac roedd Penfro dan warchae clòs. Arfogodd Poyer long ag wyth gwn ar ei gost ei hun i fynd i geisio help, a daliwyd hi. O’r diwedd hwyliodd dwy o longau’r Senedd, y Leopard a’r Swallow, i mewn i’r Aber. Aeth Poyer a Rowland Laugharne ar fwrdd y llong, a chyda chant a hanner o forwyr ar fenthyg aeth Laugharne allan a chipio Ystagbwll a Threfloyne. Roedd y dref fach ar y graig wedi dal allan yn erbyn sir gyfan.[[cite:pb-laws-poyer42]]",
        "-> person-john-poyer.html | John Poyer, maer Penfro",
        "Yn 1648, pan orchmynnodd y Senedd i filwyr De Cymru fynd adref heb eu cyflog, cyhoeddodd Poyer a Rowland Laugharne dros y brenin.[[cite:pb-cadw-list,pb-laws-1648]] Daeth Oliver Cromwell ei hun. Am saith wythnos ni allai dorri i mewn: neidiai ei ergydion, meddai Laws, oddi ar yr hen furiau calchfaen fel cenllysg. Gwnaeth newyn yr hyn na allai’r gynnau, ac ildiodd y castell ar 11 Gorffennaf 1648.[[cite:pb-laws-after,g20-cadw-pembroke]]",
        "-> battle-the-siege-of-pembroke-1648.html | Gwarchae Cromwell ar Benfro, 1648",
        "Gofalodd Cromwell na fyddai’n dal allan eto. Gosodwyd powdr gwn yn nhyrau’r ffrynt deheuol a chwythu eu hwynebau allanol allan, a thynnwyd rhannau o fur y dref i lawr.[[cite:pb-trust-timeline]] Chwythwyd tŵr y Barbican i fyny a difrodwyd tyrau’r ward allanol.[[cite:pb-cadw-list]]",
        "## Adfail ac aileni",
        "Am fwy na dwy ganrif bu’r castell yn adfail dan deulu Pryse Gogerddan. Cymerodd pobl leol ei gerrig, a daeth yr arlunwyr Rhamantaidd i’w baentio.[[cite:pb-trust-trust]] Yn 1880–83 prydlesodd yr hynafiaethydd J. R. Cobb ef ac adfer rhan ohono.[[cite:g03-cadw-pembroke-castle,pb-trust-trust]]",
        "Dechreuodd yr aileni mawr yn 1928, pan brynodd yr Uwchfrigadydd Syr Ivor Philipps yr adfeilion.[[cite:g20-cadw-pembroke]] Adferwyd y gorthwr yn 1928–30, ailgodwyd Tŵr Harri VII a Thŵr y Porth Gorllewinol yn 1929–31, a thŵr y Barbican yn 1930.[[cite:pb-cadw-list]] Erbyn yr Ail Ryfel Byd roedd y gwaith ar ben.[[cite:pb-trust-trust]] Yn 1969 rhoddodd ei ferch, Mrs Basil Ramsden, y castell mewn ymddiriedolaeth elusennol dan ofal y teulu a phobl Penfro, sy’n gofalu amdano o hyd.[[cite:pb-trust-trust]]",
        "## Ymweld heddiw",
        "Mae Castell Penfro wedi’i restru’n Radd I ers 1951 fel un o gestyll canoloesol rhagorol Prydain.[[cite:pb-cadw-list]] Mae ar agor drwy’r flwyddyn.[[cite:pb-trust-trust]] Mae teithiau tywys am ddim bob dydd.[[cite:pl-pembroke-henry]]",
        "Gallwch ddringo’r grisiau y tu mewn i orthwr Marshal hyd at y gromen, mynd i lawr y grisiau yn y graig o’r Neuadd Fawr i’r Wogan, a sefyll yn Nhŵr Harri VII, lle mae golygfa’n dangos geni’r brenin a ffilm yn adrodd hanes Siasbar Tudur.[[cite:pb-laws-keep,g20-cadw-pembroke,pb-trust-henry]] O dan y muriau mae Pwll y Felin yn llenwi’r hen gilfach lanw, a thros y dŵr saif Monkton, lle sefydlodd Arnulf briordy yn 1098.[[cite:g72-monastic-pembroke]]",
        "## Rhagor am Gastell Penfro",
        "-> battle-the-siege-of-pembroke.html | Gerallt o Windsor a gwarchae 1096",
        "-> event-harri-tudur-is-born.html | Geni Harri Tudur ym Mhenfro, 1457",
        "-> person-jasper-tudor.html | Siasbar Tudur, yr iarll a wnaeth Gymro’n frenin",
        "-> battle-the-siege-of-pembroke-1648.html | Cromwell o flaen Penfro, 1648",
        "-> person-john-poyer.html | John Poyer, y maer a ddaliodd Benfro",
        "-> town-pembroke.html | Tref Penfro",
    ],
)
