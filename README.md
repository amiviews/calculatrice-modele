# Calculatrice d'équipe

Modèle pour l'exercice en équipe du **séminaire Git et GitHub** – UNITECH, dimanche 27 décembre 2026 (module 6, exercice 7 du guide de l'étudiant).

L'objectif n'est pas la calculatrice : c'est d'apprendre à **travailler à plusieurs sur le même projet** avec des branches, des pull requests et des relectures.

## Le programme

`calc.py` affiche un menu, demande un choix et deux nombres, puis fait l'opération choisie. Au départ, aucune opération n'est programmée : c'est votre équipe qui va les écrire.

```bash
python calc.py
```

## Les rôles dans l'équipe

| Membre | Opération à programmer | Nom de la branche |
| --- | --- | --- |
| Membre 1 | Addition (`a + b`) | `addition` |
| Membre 2 | Soustraction (`a - b`) | `soustraction` |
| Membre 3 | Multiplication (`a * b`) | `multiplication` |
| Membre 4 | Division (`a / b`), avec un message si b vaut 0 | `division` |

Une équipe de 3 ? Le responsable du dépôt programme aussi la division.

## Étape 1 – Le responsable crée le dépôt de l'équipe

1. Touchez le bouton vert **Use this template › Create a new repository**.
2. Nom : `calculatrice-equipe-<numéro>`, par exemple `calculatrice-equipe-3` ; cochez **Public**.
3. Dans **Settings › Collaborators**, invitez chaque membre avec son nom d'utilisateur GitHub.
4. Chaque membre accepte l'invitation reçue par e-mail ou dans GitHub.

## Étape 2 – Chaque membre programme son opération

```bash
git clone https://github.com/<responsable>/calculatrice-equipe-<numéro>.git
cd calculatrice-equipe-<numéro>
git switch -c <nom-de-ma-branche>
```

Ouvrez `calc.py`, trouvez **votre** bloc et remplacez la ligne « pas encore programmée » par votre calcul. Exemple pour l'addition :

```python
    resultat = a + b
    print("Résultat :", resultat)
```

Testez avec `python calc.py`, puis envoyez votre branche :

```bash
git add calc.py
git commit -m "Programmer l'addition"
git push -u origin <nom-de-ma-branche>
```

## Étape 3 – Pull request et relecture

1. Sur la page du dépôt, touchez **Compare & pull request**.
2. Décrivez ce que vous avez fait, puis **Create pull request**.
3. Un autre membre relit le code et laisse au moins un commentaire.
4. Le responsable touche **Merge pull request**.
5. Tout le monde récupère la nouvelle version :

```bash
git switch main
git pull
```

## Étape 4 – Le conflit volontaire

1. Deux membres changent **la même ligne** `titre = "..."` en haut de `calc.py`, chacun sur sa branche, avec un titre différent.
2. Ils ouvrent chacun leur pull request. La deuxième affiche un conflit.
3. Touchez **Resolve conflicts**, choisissez le titre final, supprimez les lignes `<<<<<<<`, `=======` et `>>>>>>>`, puis **Mark as resolved** et **Commit merge**.

## C'est terminé quand…

- [ ] `python calc.py` fait les quatre opérations sans erreur
- [ ] Une division par 0 affiche un message au lieu de planter
- [ ] Chaque membre a au moins une pull request fusionnée
- [ ] Chaque pull request a au moins un commentaire de relecture
- [ ] Le conflit sur le titre a été résolu

## Règles de l'équipe

- Ne jamais modifier directement `main` : toujours passer par une branche.
- Modifier **uniquement votre bloc** dans `calc.py`.
- Faire `git pull` sur `main` avant de créer une nouvelle branche.
- Relire avec bienveillance : on commente le code, pas la personne.
