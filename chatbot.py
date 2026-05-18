from tkinter import *
from tkinter import ttk
from datetime import datetime
import mysql.connector
from mysql.connector import Error

# =====================================================
# CONNEXION MYSQL
# =====================================================

def connecter_bd():
    try:
        connexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rosasse",
            database="chatbot_faq"
        )
        return connexion

    except Error as e:
        print("Erreur MySQL :", e)
        return None


# =====================================================
# CHARGER FAQ
# =====================================================

def charger_faq():

    faq = {}

    conn = connecter_bd()

    if conn:

        cur = conn.cursor()

        cur.execute("SELECT mot_cle, reponse FROM faq")

        for mot, rep in cur.fetchall():
            faq[mot.lower()] = rep

        conn.close()

    return faq


# =====================================================
# SAUVEGARDE HISTORIQUE
# =====================================================

def sauvegarder_historique(question, reponse, reconnue):

    conn = connecter_bd()

    if conn:

        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO historique(question, reponse, reconnue)
            VALUES(%s,%s,%s)
            """,
            (question, reponse, reconnue)
        )

        conn.commit()

        conn.close()


# =====================================================
# FAQ
# =====================================================

faq = charger_faq()

if not faq:

    faq = {

        "bonjour": "Bonjour 👋 Comment puis-je vous aider ?",

        "inscription": """
📚 INSCRIPTIONS

1. Retirer le formulaire
2. Remplir les informations
3. Déposer le dossier
4. Payer les frais d'inscription
""",

        "examens": """
📝 EXAMENS

Les examens commencent le 10 juin.
""",

        "emploi du temps": """
📅 EMPLOI DU TEMPS

Les cours commencent à 08h00.
""",

        "resultats": """
📊 RESULTATS

Les résultats seront affichés après les délibérations.
""",

        "bourse": """
💰 BOURSE

Veuillez contacter le service social.
""",

        "stage": """
💼 STAGE

Adressez-vous au responsable pédagogique.
""",

        "contact": """
☎️ CONTACT

Téléphone : 77 000 00 00
"""
    }


# =====================================================
# COULEURS
# =====================================================

BG_APP = "#0F172A"
BG_MENU = "#111827"
BG_CHAT = "#020817"
BG_HEADER = "#1D4ED8"

BOT_COLOR = "#1E293B"
USER_COLOR = "#2563EB"

TEXT_WHITE = "#FFFFFF"
TEXT_GRAY = "#94A3B8"
TEXT_BLUE = "#60A5FA"

# =====================================================
# FENETRE
# =====================================================

fenetre = Tk()

fenetre.title("Chatbot FAQ Étudiant")

fenetre.geometry("1400x780")

fenetre.config(bg=BG_APP)

# =====================================================
# MENU GAUCHE
# =====================================================

menu = Frame(
    fenetre,
    bg=BG_MENU,
    width=300
)

menu.pack(side=LEFT, fill=Y)

menu.pack_propagate(False)

# =====================================================
# LOGO
# =====================================================

logo_frame = Frame(menu, bg=BG_MENU)

logo_frame.pack(fill=X, padx=20, pady=25)

logo_canvas = Canvas(
    logo_frame,
    width=60,
    height=60,
    bg=BG_MENU,
    highlightthickness=0
)

logo_canvas.pack(side=LEFT)

logo_canvas.create_oval(
    5,
    5,
    55,
    55,
    fill="#2563EB",
    outline=""
)

logo_canvas.create_text(
    30,
    30,
    text="🎓",
    font=("Arial", 22)
)

titre_frame = Frame(logo_frame, bg=BG_MENU)

titre_frame.pack(side=LEFT, padx=10)

Label(
    titre_frame,
    text="Chatbot FAQ",
    bg=BG_MENU,
    fg=TEXT_WHITE,
    font=("Segoe UI", 16, "bold")
).pack(anchor="w")

Label(
    titre_frame,
    text="Étudiant",
    bg=BG_MENU,
    fg=TEXT_BLUE,
    font=("Segoe UI", 15, "bold")
).pack(anchor="w")

Label(
    titre_frame,
    text="Votre assistant académique",
    bg=BG_MENU,
    fg=TEXT_GRAY,
    font=("Segoe UI", 9)
).pack(anchor="w")

# =====================================================
# BOUTONS MENU
# =====================================================

def bouton_menu(texte, icone, actif=False, commande=None):

    couleur = "#2563EB" if actif else BG_MENU

    frame = Frame(menu, bg=couleur, cursor="hand2")

    frame.pack(fill=X, padx=10, pady=3)

    label = Label(
        frame,
        text=f"{icone}  {texte}",
        bg=couleur,
        fg=TEXT_WHITE,
        font=("Segoe UI", 11),
        anchor="w",
        padx=15,
        pady=12
    )

    label.pack(fill=X)

    def entrer(e):

        if not actif:
            frame.config(bg="#1E293B")
            label.config(bg="#1E293B")

    def sortir(e):

        if not actif:
            frame.config(bg=BG_MENU)
            label.config(bg=BG_MENU)

    frame.bind("<Enter>", entrer)
    frame.bind("<Leave>", sortir)

    label.bind("<Enter>", entrer)
    label.bind("<Leave>", sortir)

    if commande:
        frame.bind("<Button-1>", lambda e: commande())
        label.bind("<Button-1>", lambda e: commande())


bouton_menu("Conversation", "💬", True)

bouton_menu("Questions fréquentes", "❓")

bouton_menu("Catégories", "📚")

bouton_menu("Annonces", "📢")

bouton_menu("À propos", "ℹ️")

# =====================================================
# TITRE CATEGORIES
# =====================================================

Label(
    menu,
    text="CATÉGORIES",
    bg=BG_MENU,
    fg=TEXT_BLUE,
    font=("Segoe UI", 10, "bold")
).pack(anchor="w", padx=20, pady=(20, 10))

# =====================================================
# CATEGORIES
# =====================================================

categories = [

    ("📋", "inscription"),
    ("📝", "examens"),
    ("📅", "emploi du temps"),
    ("📊", "resultats"),
    ("💰", "bourse"),
    ("💼", "stage"),
    ("🏢", "administration"),
    ("📚", "bibliotheque"),
    ("📶", "wifi"),
]

for icone, mot in categories:

    cat = Frame(menu, bg="#1E293B", cursor="hand2")

    cat.pack(fill=X, padx=15, pady=3)

    label = Label(
        cat,
        text=f"{icone}  {mot.title()}",
        bg="#1E293B",
        fg=TEXT_WHITE,
        font=("Segoe UI", 10),
        anchor="w",
        padx=12,
        pady=12
    )

    label.pack(fill=X)

    def cliquer(m=mot):

        entree.delete(0, END)

        entree.insert(0, m)

        envoyer()

    cat.bind("<Button-1>", lambda e, c=cliquer: c())

    label.bind("<Button-1>", lambda e, c=cliquer: c())

# =====================================================
# BAS MENU
# =====================================================

bas_menu = Frame(menu, bg=BG_MENU)

bas_menu.pack(side=BOTTOM, fill=X, padx=20, pady=20)

heure_label = Label(
    bas_menu,
    text="",
    bg=BG_MENU,
    fg=TEXT_GRAY,
    font=("Segoe UI", 10)
)

heure_label.pack(anchor="w")

date_label = Label(
    bas_menu,
    text=datetime.now().strftime("%d %B %Y"),
    bg=BG_MENU,
    fg=TEXT_GRAY,
    font=("Segoe UI", 10)
)

date_label.pack(anchor="w", pady=5)

def maj_heure():

    heure_label.config(
        text="🕒 " + datetime.now().strftime("%H:%M:%S")
    )

    fenetre.after(1000, maj_heure)

maj_heure()

# =====================================================
# PARTIE DROITE
# =====================================================

droite = Frame(
    fenetre,
    bg=BG_CHAT
)

droite.pack(side=RIGHT, fill=BOTH, expand=True)

# =====================================================
# HEADER
# =====================================================

header = Frame(
    droite,
    bg=BG_HEADER,
    height=120
)

header.pack(fill=X)

header.pack_propagate(False)

Label(
    header,
    text="Bonjour 👋",
    bg=BG_HEADER,
    fg=TEXT_WHITE,
    font=("Segoe UI", 26, "bold")
).pack(anchor="w", padx=35, pady=(15, 0))

Label(
    header,
    text="Je suis votre assistant académique.\nPosez vos questions académiques ici.",
    bg=BG_HEADER,
    fg="#CFD8DC",
    font=("Segoe UI", 11)
).pack(anchor="w", padx=35)

Label(
    header,
    text="🎓 Assistance académique et administrative",
    bg=BG_HEADER,
    fg="white",
    font=("Segoe UI", 10, "italic")
).pack(anchor="w", padx=35, pady=(4, 0))

# =====================================================
# CONTAINER MESSAGES
# =====================================================

container = Frame(
    droite,
    bg=BG_CHAT
)

container.pack(
    fill=BOTH,
    expand=True,
    pady=(10, 0)
)

# =====================================================
# CANVAS
# =====================================================

canvas = Canvas(
    container,
    bg=BG_CHAT,
    highlightthickness=0
)

scrollbar = Scrollbar(
    container,
    orient=VERTICAL,
    command=canvas.yview
)

frame_messages = Frame(
    canvas,
    bg=BG_CHAT
)

frame_messages.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window(
    (0, 0),
    window=frame_messages,
    anchor="nw"
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.pack(side=LEFT, fill=BOTH, expand=True)

scrollbar.pack(side=RIGHT, fill=Y)

# =====================================================
# SCROLL SOURIS
# =====================================================

def scroll_souris(event):

    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

canvas.bind_all("<MouseWheel>", scroll_souris)

# =====================================================
# AJOUTER MESSAGE
# =====================================================

def ajouter_message(texte, expediteur):

    heure = datetime.now().strftime("%H:%M")

    ligne = Frame(
        frame_messages,
        bg=BG_CHAT
    )

    ligne.pack(fill=X, pady=10, padx=20)

    if expediteur == "bot":

        bulle = Frame(
            ligne,
            bg=BOT_COLOR,
            padx=15,
            pady=10
        )

        bulle.pack(anchor="w")

        Label(
            bulle,
            text=texte,
            bg=BOT_COLOR,
            fg=TEXT_WHITE,
            font=("Segoe UI", 11),
            justify=LEFT,
            wraplength=650
        ).pack(anchor="w")

        Label(
            ligne,
            text=heure,
            bg=BG_CHAT,
            fg=TEXT_GRAY,
            font=("Segoe UI", 8)
        ).pack(anchor="w", padx=5)

    else:

        bulle = Frame(
            ligne,
            bg=USER_COLOR,
            padx=15,
            pady=10
        )

        bulle.pack(anchor="e", padx=10)

        Label(
            bulle,
            text=texte,
            bg=USER_COLOR,
            fg=TEXT_WHITE,
            font=("Segoe UI", 11),
            justify=LEFT,
            wraplength=350
        ).pack(anchor="e")

        Label(
            ligne,
            text=heure + " ✓✓",
            bg=BG_CHAT,
            fg=TEXT_GRAY,
            font=("Segoe UI", 8)
        ).pack(anchor="e", padx=10)

    canvas.update_idletasks()

    canvas.yview_moveto(1.0)

# =====================================================
# ENVOYER MESSAGE
# =====================================================

def envoyer():

    question = entree.get().strip()

    if question == "" or question == "Posez votre question académique...":
        return

    ajouter_message(question, "user")

    reponse = "Désolé, je ne comprends pas votre question."

    reconnue = False

    question_lower = question.lower()

    for mot in faq:

        if mot in question_lower or question_lower in mot:

            reponse = faq[mot]

            reconnue = True

            break

    fenetre.after(
        500,
        lambda: ajouter_message(reponse, "bot")
    )

    sauvegarder_historique(
        question,
        reponse,
        reconnue
    )

    entree.delete(0, END)

# =====================================================
# BARRE SAISIE
# =====================================================

barre = Frame(
    droite,
    bg="#111827",
    pady=10
)

barre.pack(fill=X, padx=15, pady=10)

entree = Entry(
    barre,
    bg="#1E293B",
    fg=TEXT_GRAY,
    relief=FLAT,
    font=("Segoe UI", 12),
    insertbackground="white"
)

entree.pack(
    side=LEFT,
    fill=X,
    expand=True,
    padx=(15, 10),
    ipady=12
)

entree.insert(
    0,
    "Posez votre question académique..."
)

def focus_in(e):

    if entree.get() == "Posez votre question académique...":

        entree.delete(0, END)

        entree.config(fg=TEXT_WHITE)

def focus_out(e):

    if entree.get() == "":

        entree.insert(
            0,
            "Posez votre question académique..."
        )

        entree.config(fg=TEXT_GRAY)

entree.bind("<FocusIn>", focus_in)

entree.bind("<FocusOut>", focus_out)

entree.bind("<Return>", lambda e: envoyer())

# =====================================================
# BOUTON ENVOYER
# =====================================================

btn = Button(
    barre,
    text="➤",
    command=envoyer,
    bg="#2563EB",
    fg="white",
    relief=FLAT,
    font=("Arial", 15, "bold"),
    padx=20,
    pady=8,
    cursor="hand2"
)

btn.pack(side=RIGHT, padx=(0, 10))

# =====================================================
# MESSAGE INITIAL
# =====================================================

fenetre.after(
    500,
    lambda: ajouter_message(
        "Bonjour 👋\nComment puis-je vous aider aujourd'hui ?",
        "bot"
    )
)

# =====================================================
# HISTORIQUE
# =====================================================

def voir_historique():

    conn = connecter_bd()

    if not conn:
        return

    historique = Toplevel(fenetre)

    historique.title("Historique")

    historique.geometry("950x500")

    historique.config(bg=BG_APP)

    Label(
        historique,
        text="📋 Historique des conversations",
        bg=BG_APP,
        fg=TEXT_WHITE,
        font=("Segoe UI", 16, "bold")
    ).pack(pady=15)

    colonnes = (
        "date",
        "question",
        "reponse",
        "reconnue"
    )

    table = ttk.Treeview(
        historique,
        columns=colonnes,
        show="headings"
    )

    table.heading("date", text="Date")

    table.heading("question", text="Question")

    table.heading("reponse", text="Réponse")

    table.heading("reconnue", text="Reconnue")

    table.column("date", width=140)

    table.column("question", width=220)

    table.column("reponse", width=450)

    table.column("reconnue", width=100)

    table.pack(
        fill=BOTH,
        expand=True,
        padx=15,
        pady=15
    )

    cur = conn.cursor()

    cur.execute(
        """
        SELECT created_at, question, reponse, reconnue
        FROM historique
        ORDER BY created_at DESC
        """
    )

    for row in cur.fetchall():

        date, question, reponse, reconnue = row

        table.insert(
            "",
            END,
            values=(
                str(date)[:16],
                question,
                reponse[:70],
                "✅" if reconnue else "❌"
            )
        )

    conn.close()

# =====================================================
# BOUTON HISTORIQUE
# =====================================================

bouton_menu(
    "Historique",
    "🕐",
    commande=voir_historique
)

# =====================================================
# MAINLOOP
# =====================================================

fenetre.mainloop()


