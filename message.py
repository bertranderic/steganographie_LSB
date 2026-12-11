from stegano import lsb
import tkinter as tk
from tkinter import filedialog, messagebox

def ouvrir_fichier():
    fichier = filedialog.askopenfilename(
        title="Choisir une image PNG",
        filetypes=[("Fichiers image", "*.png")]
    )
    if fichier:
        entree_fichier.delete(0, tk.END)
        entree_fichier.insert(0, fichier)

def cacher_message():
    chemin = entree_fichier.get()
    message = entree_message.get()
    
    if not chemin or not message:
        messagebox.showwarning("Attention", "Choisis une image PNG et écris un message.")
        return
        
    image_secrete = lsb.hide(chemin, message)
    image_secrete.save("image_modifiee.png")
    label_resultat.config(text="Succès ! Image enregistrée sous 'image_modifiee.png'")

def reveler_message():
    chemin = entree_fichier.get()
    if not chemin:
        messagebox.showwarning("Attention", "Choisis une image à analyser.")
        return
        
    try:
        message_cache = lsb.reveal(chemin)
        if message_cache:
            label_resultat.config(text=f"Message trouvé : {message_cache}")
        else:
            label_resultat.config(text="Aucun message caché détecté.")
    except Exception as e:
        label_resultat.config(text=f"Erreur lors de la lecture : {e}")

# Création de la fenêtre
root = tk.Tk()
root.title("Stéganographie LSB")

# Sélection du fichier
entree_fichier = tk.Entry(root, width=50)
entree_fichier.pack(padx=10, pady=5)

btn_parcourir = tk.Button(root, text="Parcourir (PNG)", command=ouvrir_fichier)
btn_parcourir.pack(pady=5)

# Champ pour le message secret
tk.Label(root, text="Message à cacher :").pack(pady=(10, 0))
entree_message = tk.Entry(root, width=50)
entree_message.pack(padx=10, pady=5)

# Boutons d'action
btn_cacher = tk.Button(root, text="Cacher le message", command=cacher_message)
btn_cacher.pack(pady=5)

btn_reveler = tk.Button(root, text="Révéler un message", command=reveler_message)
btn_reveler.pack(pady=5)

# Zone d'affichage du résultat
label_resultat = tk.Label(root, text="", fg="blue")
label_resultat.pack(pady=10)

root.mainloop()