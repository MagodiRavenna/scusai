import streamlit as st
import random

st.set_page_config(page_title="ScusAI", page_icon="🦥")

st.title("🦥 ScusAI")
st.subheader("Non mentire. Delegalo.")

st.write("Genera una scusa professionale, credibile o completamente corporate.")

cosa_evitare = st.selectbox(
    "Cosa devi evitare?",
    [
        "Arrivo in ritardo",
        "Riunione",
        "Cena con amici",
        "Appuntamento",
        "Telefonata",
        "Lavoro",
        "Università",
        "Palestra",
        "Evento familiare",
        "Altro"
    ]
)

tono = st.selectbox(
    "Che tono vuoi?",
    [
        "Professionale",
        "Amichevole",
        "Corporate",
        "Drammatico",
        "Misterioso",
        "Assurdamente serio"
    ]
)

intensita = st.selectbox(
    "Intensità della scusa",
    [
        "Leggera",
        "Media",
        "Catastrofica"
    ]
)

modalita_corporate = st.checkbox("Attiva modalità Corporate")

scuse_base = {
    "Arrivo in ritardo": [
        "Ciao, purtroppo ho avuto un piccolo imprevisto logistico e arrivo con un po' di ritardo.",
        "Sto arrivando, ho avuto un contrattempo sulla gestione degli spostamenti."
    ],
    "Riunione": [
        "Ciao, purtroppo ho un imprevisto e non riesco a partecipare alla riunione.",
        "Mi dispiace, oggi non riesco a essere presente al meeting."
    ],
    "Cena con amici": [
        "Ragazzi, mi spiace ma oggi mi si è incastrata una cosa all'ultimo.",
        "Mi dispiace tantissimo, ma stasera non riesco a esserci."
    ],
    "Appuntamento": [
        "Mi dispiace, ho avuto un imprevisto e devo rimandare.",
        "Purtroppo oggi non riesco a rispettare l'appuntamento."
    ],
    "Telefonata": [
        "Ciao, ora non riesco a parlare. Ti scrivo appena posso.",
        "In questo momento sono un po' incastrato, possiamo sentirci più tardi?"
    ],
    "Lavoro": [
        "Ho avuto alcune priorità urgenti da gestire e sto riallineando le attività.",
        "Mi sto occupando di alcune urgenze operative e ti aggiorno appena possibile."
    ],
    "Università": [
        "Ho avuto un imprevisto e non riesco a seguire come previsto.",
        "Oggi sono un po' indietro con alcune cose e devo recuperare."
    ],
    "Palestra": [
        "Oggi preferisco recuperare energie e rimandare l'allenamento.",
        "Sono un po' scarico, meglio evitare di allenarmi male."
    ],
    "Evento familiare": [
        "Mi dispiace, ma questa settimana siamo davvero pieni di impegni.",
        "Purtroppo oggi non riusciamo a partecipare come avremmo voluto."
    ],
    "Altro": [
        "Mi dispiace, ho avuto un imprevisto e devo riorganizzarmi.",
        "Purtroppo oggi non riesco, ti aggiorno appena posso."
    ]
}

frasi_corporate = [
    "L'attività è stata momentaneamente riallocata a causa di priorità emergenti.",
    "Sto ancora raccogliendo elementi utili per una valutazione completa.",
    "È necessario riallineare gli stakeholder prima di procedere.",
    "A causa di una sovrapposizione operativa, devo rivedere la pianificazione.",
    "La situazione richiede un aggiornamento delle priorità nel breve termine."
]

def modifica_tono(scusa, tono):
    if tono == "Professionale":
        return scusa
    if tono == "Amichevole":
        return scusa.replace("purtroppo", "mi spiace davvero, ma")
    if tono == "Corporate":
        return random.choice(frasi_corporate)
    if tono == "Drammatico":
        return scusa + " La giornata ha preso una piega più complicata del previsto."
    if tono == "Misterioso":
        return scusa + " Ti spiegherò meglio appena possibile."
    if tono == "Assurdamente serio":
        return scusa + " La situazione richiede massima attenzione e sangue freddo."
    return scusa

def modifica_intensita(scusa, intensita):
    if intensita == "Leggera":
        return scusa
    if intensita == "Media":
        return scusa + " Mi dispiace per il disagio."
    if intensita == "Catastrofica":
        return scusa + " È stata una concatenazione di eventi totalmente fuori controllo."
    return scusa

if st.button("Genera scusa"):
    if modalita_corporate:
        scusa = random.choice(frasi_corporate)
    else:
        scusa = random.choice(scuse_base[cosa_evitare])
        scusa = modifica_tono(scusa, tono)
        scusa = modifica_intensita(scusa, intensita)

    st.success(scusa)

    st.text_area("Copia la tua scusa:", scusa, height=100)

st.divider()

st.header("Traduttore Verità → Scusa")

verita = st.text_input("Scrivi la verità brutale:")

if st.button("Traduci"):
    if verita.strip() == "":
        st.warning("Scrivi prima una verità.")
    else:
        traduzioni = [
            "Oggi ho bisogno di riorganizzare alcune priorità personali.",
            "Mi sono reso conto che non riuscirei a esserci con la giusta energia.",
            "Ho avuto una sovrapposizione imprevista e devo rimandare.",
            "Preferisco gestirla con più lucidità in un altro momento.",
            "La situazione richiede un piccolo riallineamento dei tempi."
        ]

        risultato = random.choice(traduzioni)
        st.info(risultato)
        st.text_area("Copia la versione socialmente accettabile:", risultato, height=100)