## Rubrica personalizzata

Questa app è un semplice esercizio di programmazione con paradigma OOP. L'app è una rubrica personalizzata, utilizzabile sia tramite notebook che tramite terminale. 
I dati vengono salvati in formato JSON ogni volta che si entra o si esce dalla rubrica all'interno di una cartella 'data/'.
Il file JSON ha una struttura di questo tipo
```
{
    'Contatti':{
        uuid-utente:{
            Nome:'nome-utente',
            Cognome:'cognome-utente',
            Cellulare:'cellulare-utente',
            E-mail:'e-mail-utente' (opzionale),
            Fisso:'numero-fisso-utente (opzionale)
        },
    }
    'Cellulari':{
        numero-di-cellulare-utente-1: uuid-utente-1
        },
    'Contatti Speciali:{
        uuid-utente:{
            Nome:'nome-utente',
            Cognome:'cognome-utente',
            Cellulare:'cellulare-utente',
            E-mail:'e-mail-utente' (opzionale),
            Fisso:'numero-fisso-utente (opzionale)
        }
    }
}
```

Tramite la rubrica è possibile 
- Creare nuovi contatti
- Modificarli
- Cancellarli
- Selezionare e cancellare più contatti per volta
- Pinnare/Unpinnare i contatti preferiti
- Effettuare ricerche di contatto per nome o per cognome
Ogni volta che si entra ed esce dalla rubrica il file json viene aggiornato con le nuove informazioni aggiunte e re-importato alla prossima sessione.

