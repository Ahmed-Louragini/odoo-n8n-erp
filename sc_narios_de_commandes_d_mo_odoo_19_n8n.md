# Scénarios de commandes (Membre 2 — Démo Odoo 19)

Objectif : avoir un petit jeu de commandes cohérent pour illustrer la boutique e-commerce et permettre à l’équipe de tester les workflows n8n (chatbot + relance panier abandonné).

## 1. Panier abandonné (test relance — Membre 5)
* **Client :** Ahmed Ben Ali (`ahmed.benali.test@example.com`)
* **Contenu :** 1x `TECH-001` (Casque Bluetooth Pro)
* **État dans Odoo :** Devis / panier non confirmé (non payé)
* **Ce qu’on vérifie :** déclenchement du workflow de relance et personnalisation du message

## 2. Commande confirmée / en cours (test chatbot — Membre 4)
* **Client :** Sarra Mansouri (`sarra.mansouri.test@example.com`)
* **Contenu :** 1x `TECH-004` (Écouteurs Sans Fil) + 1x `TECH-005` (Support PC Aluminium)
* **État dans Odoo :** Bon de commande confirmé, livraison pas encore terminée
* **Ce qu’on vérifie :** le chatbot remonte bien le statut de commande sans erreur

## 3. Commande livrée et facturée (parcours complet)
* **Client :** Youssef Trabelsi (`youssef.trabelsi.test@example.com`)
* **Contenu :** 1x `TECH-006` (Webcam HD 1080p)
* **État dans Odoo :** Expédition validée + facture confirmée et payée
* **Ce qu’on vérifie :** cohérence stock, ventes et facturation

## 4. Cas limite : rupture de stock (test chatbot — Membre 4)
* **Client :** Meriem Gharbi (ou visiteur sur `/shop`)
* **Produit ciblé :** `TECH-003` (Clavier Mécanique AZERTY, stock `0`)
* **Ce qu’on vérifie :** réponse claire du chatbot (rupture + proposition d’alternative en stock comme `TECH-002` en stock faible ou `TECH-008`)

---

### Note rapide pour l’équipe
Après création dans Odoo, note juste les références exactes (`SO00...`, `INV/...`) dans le `README.md` ou un petit tableau partagé pour la démo live.