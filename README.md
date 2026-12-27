# www.lejournaldesopticiens.fr : Le Journal des Opticiens

Site d'actualité automatique pour **les porteurs de lunettes et de lentilles** (lu aussi par les opticiens),
sur le modèle d'opticeum.com.

- **le robot** (`pipeline/`) publie environ 3 articles par jour et jusqu'à 10 brèves « Le fil » (démarrage prudent),
  dans 4 rubriques : Prix et remboursements, Vos droits, Bien acheter, Métier d'opticien ;
- **partage des sujets** : Le Journal des Opticiens = le côté client (acheter, payer, se faire rembourser, ses droits) et les carrières ;
  Optiquali = la profession, le marché, les produits ; Opticeum = la santé de la vue et de l'audition ;
- chaque article s'appuie sur la lecture d'au moins un article source et cite ses sources ; mention IA obligatoire (AI Act, art. 50) ;
- photos : Wikimedia Commons uniquement ;
- IA : 3 modèles Groq en cascade, puis Gemini en secours (délai 90 s) ; persona « magazine de consommation » dans `config.yaml`.

Tout se règle dans `config.yaml`. Adresse officielle : https://www.lejournaldesopticiens.fr (la version sans www y est redirigée par le .htaccess).

## Secrets GitHub (Settings → Secrets and variables → Actions)

`FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`, `FTP_DOSSIER` (`lejournaldesopticiens/`), `GROQ_API_KEY`, `GEMINI_API_KEY`.
Sans `FTP_DOSSIER`, rien n'est envoyé sur OVH (sécurité). Pas de newsletter pour le moment.

Hébergement : OVH, hébergement mic-conseil.fr (compte pm60821-ovh), multisite, dossier `lejournaldesopticiens`.

## Horaires

Passage complet à 38 de chaque heure, brèves seules à 08 (heure UTC dans les workflows), décalés des autres sites.
