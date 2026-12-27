# Guide Membre 4 — Workflow n8n n°1 (Agent IA / Chatbot Odoo)

Ce guide explique comment configurer, tester et intégrer le chatbot IA dans Odoo 19 + n8n.

## Fichiers fournis
- `workflows/chatbot_ia_ecommerce.json` : Workflow n8n complet prêt à être importé.
- `odoo_chatbot_widget.html` : Widget de chat (HTML/CSS/JS) à intégrer sur le site web Odoo.

---

## 1. Importer le workflow dans n8n
1. Lancez votre stack Docker (`docker compose up -d`).
2. Ouvrez n8n sur `http://localhost:5678`.
3. Créez un nouveau workflow -> menu `...` (en haut à droite) -> **Import from File...** -> sélectionnez `workflows/chatbot_ia_ecommerce.json`.

## 2. Configurer les accès (LLM + Odoo)
1. **Modèle IA (`OpenAI Chat Model`)** :
   - Cliquez sur le nœud `OpenAI Chat Model` et ajoutez votre clé API OpenAI.
   - *(Optionnel)* Si vous utilisez **Google Gemini** ou **Groq / Ollama**, supprimez le nœud `OpenAI Chat Model` et connectez le nœud Chat Model de votre choix sur l'entrée `Model` de `AI Agent E-Commerce`.
2. **Identifiants Odoo dans les trois outils (`Outil Stock Odoo`, `Outil Suivi Commande Odoo` & `Outil Fidelite Odoo`)** :
   - Ouvrez chacun des trois nœuds Code Tool.
   - En haut du script, vérifiez/modifiez :
     ```js
     const ODOO_URL = 'http://odoo:8069/jsonrpc';
     const ODOO_DB = 'odoo';     // Nom exact de votre base PostgreSQL/Odoo
     const ODOO_USER = 'admin';  // Email/login administrateur Odoo
     const ODOO_PASS = 'admin';  // Mot de passe ou clé API Odoo
     ```
   - *Note :* `http://odoo:8069` fonctionne car Odoo et n8n sont sur le même réseau Docker (`docker-compose.yml`). Si le service Odoo porte un autre nom dans votre `docker-compose.yml`, remplacez `odoo` par le nom du service.

## 3. Activer le workflow
1. Passez le switch en haut à droite de **Inactive** à **Active**.
2. L'URL de production du Webhook sera : `http://localhost:5678/webhook/odoo-chatbot`.

## 4. Brancher le chatbot sur le site Odoo
1. Connectez-vous à Odoo (`http://localhost:8069`) en tant qu'administrateur.
2. Allez dans **Site Web** -> **Aller sur le site web**.
3. En haut à droite, cliquez sur **Site** -> **Éditeur HTML / CSS / JS** (ou demandez au Membre 2 de l'intégrer dans l'emplacement prévu).
4. Collez le contenu de `odoo_chatbot_widget.html` juste avant la balise `</body>` (dans la vue `layout` ou `footer`).
5. Sauvegardez et rechargez la page : la bulle 💬 apparaît en bas à droite.

## 5. Tester le workflow (PowerShell / curl)
Vous pouvez tester l'API du chatbot directement sans passer par l'interface :

```powershell
Invoke-RestMethod -Uri "http://localhost:5678/webhook/odoo-chatbot" -Method Post -ContentType "application/json" -Body '{"message": "Avez-vous des chaises en stock ?", "sessionId": "test-1"}'
```

Test suivi de commande :
```powershell
Invoke-RestMethod -Uri "http://localhost:5678/webhook/odoo-chatbot" -Method Post -ContentType "application/json" -Body '{"message": "Où en est ma commande S00001 ?", "sessionId": "test-1"}'
```

Test fidélité client (module `isg_fidelite`) :
```powershell
Invoke-RestMethod -Uri "http://localhost:5678/webhook/odoo-chatbot" -Method Post -ContentType "application/json" -Body '{"message": "Combien de points de fidélité a sarra.mansouri.test@example.com ?", "sessionId": "test-1"}'
```

## 6. Logique métier & Gestion des erreurs incluses
- **Validation d'entrée** : le nœud `Valider Message` rejette les requêtes vides avec un code HTTP `400`.
- **Seuils de stock** : `Outil Stock Odoo` classe automatiquement la quantité (`En stock`, `Stock faible (dernières pièces)` si `<= 5`, `Rupture de stock` si `<= 0`).
- **Traduction des statuts** : `Outil Suivi Commande Odoo` traduit les états techniques Odoo (`draft`, `sale`, `done`, `cancel`, `delivery_status`) en libellés compréhensibles par le client.
- **Fallback IA** : si l'Agent IA ou un outil échoue, la sortie d'erreur (`Reponse Erreur IA`) renvoie un message propre au client (HTTP `500`) au lieu de faire planter le widget.
