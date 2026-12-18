# AED · Journal de développement / Development log

## Aperçu Android / Android preview

**FR** · Une première version de démonstration a été compilée. Elle utilise des données fictives pour présenter le suivi des cotisations et les reçus hors ligne, en français et en anglais.

**EN** · The first Android demo build uses sample data to show contributions and receipts offline in French and English.

## Suivi des cotisations / Contribution tracking

**FR** · Les tests locaux couvrent les versements partiels, la double validation et la création d’un reçu. Un nouvel envoi de la même demande ne crée pas de doublon.

**EN** · Local tests cover partial payments, dual approval and receipt creation. Retrying the same request does not create a duplicate.

## Inscriptions et mandats / Registration and delegated roles

**FR** · Le prototype permet de vérifier un fichier CSV avant import, de gérer les inscriptions et de choisir les parts par cahier. Les tests couvrent aussi le retrait des droits du secrétariat.

**EN** · The prototype supports CSV previews, registration management and share selection for each savings circle. Tests also cover revoking secretary permissions.

## Connexion et droits d’accès / Sign-in and permissions

**FR** · Premiers tests locaux réussis pour la connexion, les droits du secrétariat et les inscriptions provisoires. Les doublons sont refusés.

**EN** · First local tests passed for sign-in, secretary permissions and draft registrations. Duplicate registrations are rejected.

## Cadrage du projet / Project scope

**FR** · Cadrage de la première version. Le parcours prévu couvre les inscriptions, le suivi des cotisations et les reçus en français et en anglais.

**EN** · Initial scope defined. The planned experience covers registration, contribution tracking and receipts in French and English.
