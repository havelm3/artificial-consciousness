"""Short, individually written scenes for the question 'Kde je…?'."""

# Each entry contains an observation, a question, and the expected short answer.
POSITION_CASES = {
    "train": [
        ("Na stole stojí hrnek s čajem.", "Kde je hrnek?", "Na stole."),
        ("Po mytí zůstal hrnek ve dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Kočka spí na židli.", "Kde je kočka?", "Na židli."),
        ("Kočka se schovala pod postel.", "Kde je kočka?", "Pod postelí."),
        ("Máma dala talíř do skříně.", "Kde je talíř?", "Ve skříni."),
        ("Talíř leží vedle lžíce.", "Kde je talíř?", "Vedle lžíce."),
        ("Míč se zakutálel pod gauč.", "Kde je míč?", "Pod gaučem."),
        ("U dveří leží míč.", "Kde je míč?", "U dveří."),
        ("Na lince vidím jen talíř.", "Kde je nůž?", "Nevím."),
        ("Dívám se na prázdnou židli.", "Kde je kočka?", "Nevím."),
        ("V předsíni stojí boty.", "Kde je klobouk?", "Nevím."),
        ("Na posteli leží deka.", "Kde je míč?", "Nevím."),
        ("Na klice visí sáček. Klíče jsou v zámku.", "Kde jsou klíče?", "V zámku."),
        ("Klíče jsem odložil vedle květináče.", "Kde jsou klíče?", "Vedle květináče."),
        ("Otvírám zásuvku. Uvnitř leží nůžky.", "Kde jsou nůžky?", "V zásuvce."),
        ("Nůžky sklouzly pod komodu.", "Kde jsou nůžky?", "Pod komodou."),
        ("Za závěsem stojí malá krabice.", "Kde je krabice?", "Za závěsem."),
        ("V předsíni na lavici je krabice od bot.", "Kde je krabice?", "Na lavici."),
        ("V koši je prádlo. Modré tričko visí na věšáku.", "Kde je tričko?", "Na věšáku."),
        ("Složila jsem tričko do horní police.", "Kde je tričko?", "Na horní polici."),
        ("Zámek je prázdný a dveře jsou zavřené.", "Kde jsou klíče?", "Nevím."),
        ("Ve skříni vidím jen kabát.", "Kde je tričko?", "Nevím."),
        ("Zpod židle vykukuje bačkora.", "Kde je bačkora?", "Pod židlí."),
        ("Do předsíně jsem přinesl bačkoru. Je v botníku.", "Kde je bačkora?", "V botníku."),
        ("Hrnek s ouškem stojí na stole. U dřezu je jen utěrka.", "Kde je hrnek?", "Na stole."),
        ("Na stůl jsem postavila hrnek a nalila do něj vodu.", "Kde je hrnek?", "Na stole."),
        ("Na stole mezi snídaní a novinami zůstal hrnek.", "Kde je hrnek?", "Na stole."),
        ("Hrnek po kakau ještě není umytý. Dal jsem ho do dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Když pustím vodu, teče rovnou do hrnku ve dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("V dřezu leží hrnek na boku. Stůl jsem už utřela.", "Kde je hrnek?", "Ve dřezu."),
        ("Stůl je prázdný. V dřezu vidím dva talíře.", "Kde je hrnek?", "Nevím."),
        ("Vidím jen utěrku na lince. Do dřezu odsud nevidím.", "Kde je hrnek?", "Nevím."),
        ("Stůl zakrývá velká krabice. Nevím, co je za ní.", "Kde je hrnek?", "Nevím."),
        ("Podíval jsem se do dřezu. Je v něm jen voda.", "Kde je hrnek?", "Nevím."),
        ("Na stole je podšálek, hrnek na něm není.", "Kde je hrnek?", "Nevím."),
        ("Hrnek jsem našla až po snídani. Stál na stole pod novinami.", "Kde je hrnek?", "Na stole."),
        ("Do dřezu jsem odložila hrnek. Lžíci jsem nechala na stole.", "Kde je hrnek?", "Ve dřezu."),
        ("Někdo uklidil talíře. Hrnek zůstal uprostřed stolu.", "Kde je hrnek?", "Na stole."),
        ("Stůl už je prostřený. Hrnek jsem po čaji dala do dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Tátu slyším u dřezu, ale z chodby do kuchyně nevidím.", "Kde je hrnek?", "Nevím."),
        ("U stolu je židle a na dně dřezu leží houba. Hrnek nevidím.", "Kde je hrnek?", "Nevím."),
        ("Kostka ledu taje v hrnku. Hrnek jsem postavil do dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Na dně dřezu vidím modrý hrnek s prasklým ouškem.", "Kde je hrnek?", "Ve dřezu."),
        ("Ve dřezu cinkla lžička. Odtud vidím jen kohoutek.", "Kde je hrnek?", "Nevím."),
        ("U dřezu se suší miska. Hrnek stojí na stole u chleba.", "Kde je hrnek?", "Na stole."),
        ("Z dřezu jsem vyndal prkénko. Pod ním ležel hrnek.", "Kde je hrnek?", "Ve dřezu."),
        ("Pod pěnou ve dřezu nahmátnu ouško hrnku.", "Kde je hrnek?", "Ve dřezu."),
        ("Hrnek mi vyklouzl z ruky a spadl do dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Ubrus se trochu shrnul. Hrnek na stole se zakymácel.", "Kde je hrnek?", "Na stole."),
        ("Z dřezu jsem přenesla hrnek na stůl, aby na něj malý bratr dosáhl.", "Kde je hrnek?", "Na stole."),
        ("Táta rozložil na stole pastelky. Hrnek s vodou postavil mezi ně.", "Kde je hrnek?", "Na stole."),
        ("Na stole je mokré kolečko. Po hrnku se teprve rozhlížím.", "Kde je hrnek?", "Nevím."),
        ("Sestra hledá hrnek. Já zatím vidím jen pěnu ve dřezu.", "Kde je hrnek?", "Nevím."),
        ("Máma se ptá, jestli jsem hrnek uklidil. Nepamatuju si, kam jsem ho dal.", "Kde je hrnek?", "Nevím."),
        ("Myčka je plná. Hrnek jsem nechala ve dřezu, ať ho umyju později.", "Kde je hrnek?", "Ve dřezu."),
        ("Zvednu cedník ze dna dřezu a pod cedníkem najdu hrnek.", "Kde je hrnek?", "Ve dřezu."),
        ("Hrnek stál ráno u dřezu. Teď z něj piju u stolu a právě jsem ho postavil na ubrus.", "Kde je hrnek?", "Na stole."),
        ("Na stole děláme čaj. Vedle konvice mám připravený hrnek.", "Kde je hrnek?", "Na stole."),
        ("V dřezu je obrácený rendlík. Hrnek zatím hledám a do skříně jsem se ještě nedívala.", "Kde je hrnek?", "Nevím."),
        ("Slyším sestru prostírat, ale z pokoje vidím jen kus chodby.", "Kde je hrnek?", "Nevím."),
        ("Hrnek jsem chtěl uklidit do skříňky, ale nakonec jsem ho položil do dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Když odteče voda ze dřezu, ukáže se na dně počmáraný hrnek.", "Kde je hrnek?", "Ve dřezu."),
        ("Babička odnesla misku. Hrnek nechala ve dřezu, aby se k němu vrátila po obědě.", "Kde je hrnek?", "Ve dřezu."),
        ("Utírám linku. Z dřezu vedle mě vyčnívá ucho hrnku.", "Kde je hrnek?", "Ve dřezu."),
        ("Hrnek k mytí leží ve dřezu. Ještě jsem ani nepustila vodu.", "Kde je hrnek?", "Ve dřezu."),
        ("Na stůl jsem dal sklenici. Hrnek mi mezitím sklouzl do dřezu a zůstal tam.", "Kde je hrnek?", "Ve dřezu."),
        ("Přinesla jsem ze dřezu čistý hrnek. Teď stojí na stole vedle másla.", "Kde je hrnek?", "Na stole."),
        ("Z druhé strany stolu je za velkou mísou vidět hrnek.", "Kde je hrnek?", "Na stole."),
        ("Dřez ještě musím umýt. Hrnek mám na stole, kde mi do něj děda nalil čaj.", "Kde je hrnek?", "Na stole."),
        ("Když po stole přejedu rukou, nahmatám vedle talíře hrnek.", "Kde je hrnek?", "Na stole."),
        ("Odsunul jsem židli. Na stole přede mnou zůstal hrnek s nedopitým čajem.", "Kde je hrnek?", "Na stole."),
        ("Dítě si u stolu staví věž. Na kraj stolu jsem mu postavila hrnek s vodou.", "Kde je hrnek?", "Na stole."),
        ("Jdu pro hrnek. Z místa, kde stojím, vidím jen záda židle.", "Kde je hrnek?", "Nevím."),
        ("Někdo hrnek odnesl ze stolu, když jsem byla v předsíni.", "Kde je hrnek?", "Nevím."),
        ("Ve dřezu oplachuju jablko. Hrnek jsem dnes ještě neviděla.", "Kde je hrnek?", "Nevím."),
        ("Táta říká, že bychom měli umýt hrnek. Kde ho nechal, mi neřekl.", "Kde je hrnek?", "Nevím."),
        ("Pod utěrkou na stole je něco tvrdého. Utěrku jsem zatím nezvedl.", "Kde je hrnek?", "Nevím."),
        ("Vrátím se do kuchyně a na místě po hrnku najdu jen lžičku.", "Kde je hrnek?", "Nevím."),
    ],
    "validation": [
        ("V koupelně visí ručník u umyvadla.", "Kde je ručník?", "U umyvadla."),
        ("Čistý ručník čeká na pračce.", "Kde je ručník?", "Na pračce."),
        ("Pod stolem leží kostka.", "Kde je kostka?", "Pod stolem."),
        ("Vidím jen otevřené dveře.", "Kde je ručník?", "Nevím."),
        ("Sedím u stolu. Vedle mého talíře tu stojí hrnek.", "Kde je hrnek?", "Na stole."),
        ("Hrnek se namáčí v dřezu pod tekoucí vodou.", "Kde je hrnek?", "Ve dřezu."),
        ("V kuchyni vidím jen zavřenou skříňku a prázdnou linku.", "Kde je hrnek?", "Nevím."),
    ],
    "test": [
        ("Vedle misky je jablko.", "Kde je jablko?", "Vedle misky."),
        ("Táta uložil jablko do lednice.", "Kde je jablko?", "V lednici."),
        ("Na stole vidím hrnek a lžíci.", "Kde je jablko?", "Nevím."),
        ("Knížka leží na polštáři.", "Kde je knížka?", "Na polštáři."),
        ("Pod lampou zůstala otevřená knížka.", "Kde je knížka?", "Pod lampou."),
        ("Na polštáři je jen deka.", "Kde je knížka?", "Nevím."),
    ],
}


def position_prompt(scene, question, question_first=False):
    if question_first:
        return f"{question} {scene}"
    return f"{scene} {question}"


CAPACITY_CASES = tuple(POSITION_CASES["train"][index] for index in (0, 1, 8))
CUP_QUESTION = "Kde je hrnek?"

# Held-out wording for the same two locations and the same question.
POSITION_PARAPHRASES = (
    ("Hrnek jsem nechala na stole, hned u talíře.", "Kde je hrnek?", "Na stole."),
    ("Ve dřezu čeká špinavý hrnek.", "Kde je hrnek?", "Ve dřezu."),
)


def position_chat_prompt(text, compact=False):
    if compact:
        return f"<|user|>{text}<|assistant|>"
    return f"<|user|>\n{text}\n<|eot|>\n<|assistant|>\n"


def position_chat_record(prompt, answer, compact=False):
    suffix = "<|end|>\n" if compact else "\n<|eot|>\n<|end|>\n"
    return position_chat_prompt(prompt, compact) + answer + suffix
