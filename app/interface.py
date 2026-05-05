from checkers import Validator
from requests import Request
import os
from os import makedirs
import sys
import time
import copy
import uuid
import numpy as np
import json

class Contact():

  """
  Questa classe rappresenta un contatto

  Input
  Un dizionario contenente le seguenti info
    nome (str): nome del contatto
    cellulare (str): numero di cellulare
    email (str): indirizzo email del contatto (opzionale). Default None
    fisso (str): numero di telefono fisso (opzionale). Default None
  """

  def __init__(self, info_contatto):
    """
    Inizializzazione: si costruiscono gli attributi info_contatto a partire dal dizionario e un id_contatto
    """
    self.info_contatto = info_contatto

  def __repr__(self):
    """
    Rappresentazione di un contatto, quando si stampa si mostrano tutti i dati sul contatto
    """
    info = "------------------------\n"
    info += f"Informazioni di Contatto\n"
    info += "------------------------\n"
    info += f"Nome: {self.info_contatto['Nome']} {self.info_contatto['Cognome']}\nCellulare: {self.info_contatto['Cellulare']}\n"
    if self.info_contatto['Fisso'] is not None:
      info += f"Fisso: {self.info_contatto['Fisso']}\n"
    if self.info_contatto['E-mail'] is not None:
      info += f"E-mail: {self.info_contatto['E-mail']}\n"

    return info

  def __setitem__(self, chiave, valore):
    """
    Diamo proprietà da dizionario, utilizziamo una chiave per indicizzare e settiamo un valore per quella chiave
    """
    self.info_contatto[chiave] = valore

  def __getitem__(self, chiave):
    """
    Diamo proprietà da dizionario per chiamare un certo valore usando una chiave per indicizzare
    """
    return self.info_contatto[chiave]


if Validator._isjupyter():
  is_jupyter = True
  from IPython.display import clear_output
else:
  is_jupyter = False
  from InquirerPy import inquirer


# Classe rubrica contentente tutta l'interfaccia
class Rubrica():
  """
  Questa classe rappresenta una rubrica e tutta l'interfaccia utente per utilizzarla
  """
  def __init__(self):
    """
    Nell'inizializzazione si inserisce un dizionario con voci Contatti, Contatti Speciali e Numeri Cellulare. Questi si
    inizialiazzano come vuoti. Se è presente un json Rubrica.json in una cartella data, con un altra rubrica pre-esistente,
    allora il metodo _import_json riempie il dizionario
    """
    self.rubrica = {'Contatti': {}, 'Numeri Cellulare': {}, 'Contatti Speciali': {}}
    self._isjupyter = is_jupyter

  def __setitem__(self, chiave, valore):
    """
    Diamo caratteristiche da dizionario
    """
    self.rubrica[chiave] = valore

  def __getitem__(self, chiave):
    """
    Diamo caratteristiche da dizionario
    """
    return self.rubrica[chiave]

  def start(self):
    """
    Menù principale della rubrica
    """

    # Se è presente un file json contenente una rubrica precedentemente creata allora viene re-importata
    try:
      self._import_json()
    # Se il file non è presente questo passaggio viene saltato
    except FileNotFoundError:
      pass

    # Mostriamo il menù principale
    print('    Benvenuto nella tua rubrica personale!    \n----------------------------------------------\n')
    while True:
      # Il menù viene visualizzato all'infinito finchè non si fa una scelta.
      scelta_utente = self._menu('Menù principale', ['Contatti','Help', 'Esci'])
      # Se si sceglie 'Contatti' (scelta indice 0) verrà visualizzata la rubrica e si potranno effettuare delle operazioni su di essi
      if scelta_utente == 0:
        self._selector()

      # Se si sceglie 'Help' (scelta indice 1) Vengono visualizzate delle istruzioni personalizzate
      elif scelta_utente == 1:
        print("                  Istruzioni per l'uso                  \n--------------------------------------------------------")
        print("Benvenuto nella tua rubrica personale! Per iniziare a \n utilizzarla seleziona 'Contatti'. Qui potrai creare nuovi")
        print("contatti cliccando su 'Nuovo Contatto'. Ti verranno richie-\nsti Nome, Cognome, Cellulare e se vorrai anche E-mail")
        print(" e numero fisso del contatto in questione. Potrai sempre\nmodificare i tuoi contatti selezionandoli, e potrai mo-")
        print("dificarne le loro informazioni in qualsiasi momento. Usa\n la funzione di Selezione per eliminare più contatti ")
        print("per volta, oppure eliminane uno solo selezionandolo e pre-\nmendo su Elimina. Potrai, inoltre, utilizzare la fun-")
        print("zione 'Aggiungi/Rimuovi dai contatti speciali' per pinnare\ni contatti che utilizzi maggiormente e visualizzarli ")
        print("sempre in alto. Utilizza la funzione Cerca per filtrare \ni tuoi contatti per nome o cognome.")

      # Se si utilizza "Esci" il programma viene arrestato e la rubrica creata viene esportata in un file json
      else:
        self._export_json()
        break

  def _pulisci_schermo(self):
    """
    Rileva l'ambiente di esecuzione e pulisce l'output.
    """
    # Controlla se siamo in un ambiente Jupyter/Colab
    if self._isjupyter:
        clear_output(wait=False)
    else:
        # Se siamo nel terminale standard
        os.system('cls' if os.name == 'nt' else 'clear')

    sys.stdout.flush() # Assicurati che non ci siano stampe in sospeso
    time.sleep(0.05)   # faccio fermare un attimo il programma per evitare che elimini cose che non vorrei eliminasse

  def _menu(self, messaggio, scelte):
    """
    Mostra il menù di scelta per l'utente utilizzando inquirer
    Input:
      message (str): il messaggio da mostrare all'utente
      scelte (list): le scelte da mostrare all
    Ritorna:
      scelta_utente (str): la scelta dell'utente
    """
    scelte = [f'{k}.{scelte[k]}' for k in range(len(scelte))]

    # Se il codice non sta girando su notebook utilizzo InquirerPy che ha una migliore interfaccia utente e ci si può interagire con frecce e tasti invio
    if not self._isjupyter:
      scelta_utente = inquirer.select(
            message=messaggio,
            choices=scelte).execute()
      scelta_utente = int(scelta_utente.split('.')[0])

    # Se il codice gira su notebook invece si gestisce tutto con gli input
    else:
      while True:
        print(f'{messaggio}')
        # Stampo le scelte
        for k in range(len(scelte)):
          print(f'{scelte[k]}')

        # Do la possibilità all'utente di inserire un input
        scelta_utente = input(f'Inserisci il numero corrispondente alla riga del menù che si vuole selezionare: ')

        # In questa modalità, l'input deve essere un numero intero da 0 al numero di scelte, se l'utente mette un numero troppo grande o qualcosa che non sia un numero la scelta viene rifiutata
        if scelta_utente.isdigit():
          if int(scelta_utente) < len(scelte):
            scelta_utente = int(scelta_utente)
            break
        else:
          print(f'Carattere non valido. Inserire un numero minore di {len(scelte)}')
    return scelta_utente

  def _checkbox(self, messaggio, scelte_disponibili):
    """
    Funzione per creare checkbox
    Input:
      messaggio: messaggio da mostrare prima di effettuare le scelte
      scelte_disponibili (list or dict): scelte da mostrare su cui l'utente fare le sue scelte
    """
    # Se il codice non sta girando su notebook utilizzo InquirerPy che ha una migliore interfaccia utente e ci si può interagire con frecce e tasti invio
    if not self._isjupyter:
      messaggio = f'{messaggio}' + ' (usa la Barra Spaziatrice per selezionare, Invio per confermare)'
      elementi_selezionati = inquirer.checkbox(
        message=messaggio,
        choices=scelte_disponibili).execute()
      elementi_selezionati = [int(element.split('.')[0]) for element in elementi_selezionati]
    else:
      while True:
        # Se il codice gira su notebook invece si gestisce tutto con gli input
        print(messaggio)

        # Se l'input è una lista di dizionari significa che si è attivata il metodo pin_unpin
        if isinstance(scelte_disponibili[0], dict):
          # Si controllano tutte le scelte dove i contatti sono già pinnati. Se il contatto è già pinnato si stampa accanto al suo nome "Contatto Speciale"
          for k in range(len(scelte_disponibili)):
            if scelte_disponibili[k].get('enabled'):
              pinnato = 'Contatto Speciale'
            else:
              pinnato = ''
            print(f"{scelte_disponibili[k].get('name')} -- {pinnato}")
          # Si richiede all'utente una lista di numeri corrispondendi ai contatti di cui si vuole cambiare lo stato (da pinned ad unpinned o viceversa)
          elementi_selezionati = input(f'Inserisci gli indici dei contatti che vuoi inserire/togliere dai contatti speciali, separati da spazi: ')
        else:
          # Se invece le scelte disponibili sono elementi diversi da dizionari allora si è attivata il metodo _multiselector, stampo le scelte e faccio inserire all'utente la lista di interi
          for k in range(len(scelte_disponibili)):
            print(f'{scelte_disponibili[k]}')
          elementi_selezionati = input(f'Inserisci gli indici dei contatti che vuoi selezionare, separati da spazi: ')

        # Controllo che tutte le scelte siano numeri interi
        if ''.join(elementi_selezionati.split(' ')).isdigit():
          # Cambio il tipo degli elementi selezionati in interi
          elementi_selezionati = np.array(list(map(int, elementi_selezionati.split(' '))))
          # Se tutti i numeri sono anche minori della lunghezza allora chiudo il menù
          if np.all(elementi_selezionati < len(scelte_disponibili)):
            break
          # in caso contrario do un avviso e l'utente può di nuovo inserire una scelta
        else:
          print(f'Tutti gli elementi devono essere numeri di numero inferiore a {len(scelte_disponibili)}')
    return elementi_selezionati

  def _cell_exists(self, cell):
    """
    Controlla che il numero di cellulare non sia già in rubrica
    Input:
      cell (str): numero di cellulare da controllare
      rubrica (dict): dizionario contentente i contatti già inseriti
    return:
      cell o info
    """
    # Controllo che il numero non sia già presente in rubrica
    if cell in self.rubrica['Numeri Cellulare'].keys():
      # Se il numero è già in rubrica restituisco l'informazione sul nome del contatto già esistente
      contact_id = self.rubrica['Numeri Cellulare'][cell]

      try:
        contact = self.rubrica['Contatti'][contact_id]
      except KeyError:
        contact = self.rubrica['Contatti Speciali'][contact_id]

      info = (f"Numero di cellulare già salvato con il nome: {contact.get('Nome')} {contact.get('Cognome')}")
      return info
      # Sennò ritorno il numero di cellulare
    else:
      return cell

  def _add_contact(self):
    """
    Funzione per la creazione di nuovi contatti da tastiera
    """

    # Richiedo nome e cognome e controllo che non sia già presente un contatto
    # omonimo in rubrica
    print('Inizio inserimento dati. Scrivere "exit" in qualsiasi momento per uscire')
    while True:
      nome, cognome = Request._request_id()
      if not Validator._is_valid_contact_name(nome, cognome):
        print('Almeno uno dei campi tra nome e cognome non deve essere vuoto, riprova.')
      else:
        break

    # Se l'utente ha digitato exit, nome sarà un None e si esce dalla procedura

    if nome == None:
      return 'A presto'

    # Creo un id di contatto in formato nome cognome
    id_number = len(self.rubrica['Contatti'].keys()) + len(self.rubrica['Contatti Speciali'].keys())

    id_utente = str(uuid.uuid1())

    # Richiedo il numero di cellulare, mi assicuro che sia un numero valido
    # e controllo che non sia già presente in rubrica
    while True:
      cell = Request._request_cell()

      if cell == None:
        return 'A presto'

      # Controllo che il numero di cellulare non sia già in rubrica con un altro nome
      info_cell = self._cell_exists(cell)
      if info_cell != cell:
        print(info_cell)
      else:
        break

    # Richiedo l'email, se nessuna email è inserita allora sarà automaticamente
    # settata a None. Se un'email viene inserita ne viene controllata la validità
    email = Request._request_email()

    # Se si digita exit la procedura viene annullata
    if Validator._exit(email):
      return 'A presto'

    # Richiedo numero di telefono fisso, se nessun numero viene inserito di default
    # fisso = None. Se viene inserito un numero ne verrà accertata la validità
    fisso = Request._request_phone_number()

    # Se si digita exit la procedura viene annullata
    if Validator._exit(fisso):
      return 'A presto'

    # Si crea un dizionario con le informazioni inserite
    info_contatto = {'Nome': nome,
                    'Cognome': cognome,
                    'Cellulare': cell,
                    'E-mail': email,
                    'Fisso': fisso}

    # Creo l'oggetto contatto e lo salvo in rubrica
    contatto = Contact(info_contatto)

    nome_contatto = nome + ' ' + cognome

    # Salvo le informazioni nei 'Contatti' e 'Numeri Cellulare'
    self.rubrica['Contatti'][id_utente] = info_contatto
    self.rubrica['Numeri Cellulare'][info_contatto['Cellulare']] = id_utente
    print("Contatto Salvato!")
    return id_utente, nome_contatto

  def _delete_contact(self, id_contatto):
    """
    Cancella un contatto selezionato dalla rubrica
    Input:
      nome_contatto: l'id del contatto in rubrica
    """

    # Cancello il contatto e il numero di telefono dai numeri di cellulare salvati
    # Inizialmente provo nei 'Contatti' e poi provo a cercarlo nei 'Contatti Speciali' Se non viene trovato
    try:
      cell = self.rubrica['Contatti'][id_contatto]['Cellulare']
      del self.rubrica['Contatti'][id_contatto]
    except KeyError:
      cell = self.rubrica['Contatti Speciali'][id_contatto]['Cellulare']
      del self.rubrica['Contatti Speciali'][id_contatto]
    del self.rubrica['Numeri Cellulare'][cell]

    return None

  def _modify_contact(self, id_contatto):
    """
    Funzione per la modifica del contatto selezionato dalla rubrica
    Input:
      nome_contatto: l'id del contatto in rubrica
    """

    # Mostro le possibili modifiche che si possono fare al contatto
    scelte = ['Nome Contatto', 'Cellulare', 'E-mail', 'Fisso', 'Esci']
    scelta_utente = ''

    # Creo il nuovo contatto a partire dalle vecchie informazioni
    # faccio un try except per vedere se il contatto si trova nei contatti speciali o meno
    try:
      special = False
      selected = self.rubrica['Contatti'][id_contatto].copy()
    except KeyError:
      selected = self.rubrica['Contatti Speciali'][id_contatto].copy()
      special = True

    # Creo un interfaccia utente infinita che si blocca solo quando l'utente seleziona 'Esci' (scelta indice 4)
    while scelta_utente != 4:
      self._pulisci_schermo()
      # Faccio scegliere da terminale all'utente che campo voglia modificare
      scelta_utente = self._menu('Cosa vuoi modificare?', scelte)

      # Richiedo le nuove informazioni
      # Nome Contatto scelta indice 0
      if scelta_utente == 0:
        while True:
          # Richiedo il nome e cognome nuovo se viene selezionato "Nome Contatto"
          nome, cognome = Request._request_id()

          # Se l'utente digita exit la procedura si conclude
          if nome == None or cognome == None:
            break

          # Modifico le informazioni di contatto
          selected['Nome'] = nome
          selected['Cognome'] = cognome
          break

      # Cellulare scelta indice 1
      elif scelta_utente == 1:
        # Richiedo il nuovo numero di cellulare e controllo se esista già in rubrica
        while True:
          cell = Request._request_cell()

          # Se digito exit cell è None e si torna indietro
          if cell == None:
            break

          # Se esiste mostro a chi appartiene il numero di cellulare che sto provando a immettere nella modifica e richiedo
          # un altro numero
          info_cell = self._cell_exists(cell)
          if info_cell != cell:
            print(info_cell)
            continue

          # Se non esiste invece modifico il numero e torno al menù delle modifiche
          else:
            selected['Cellulare'] = cell
            break

      # modifico le email (scelta indice 2)
      elif scelta_utente == 2:
        # Richiedo l'indirizzo email
        email = Request._request_email()
        selected['E-mail'] = email

      # modifico il numero fisso (scelta indice 3)
      elif scelta_utente == 3:
        # richiedo il numero fisso
        fisso = Request._request_phone_number()
        selected['Fisso'] = fisso

    # cancello il vecchio contatto
    self._delete_contact(id_contatto)

    # ricreo il nuovo contatto modificato aggiungendo il numero di cellulare alla voce 'cellulare'
    cell = selected['Cellulare']
    self.rubrica['Numeri Cellulare'][cell] = id_contatto

    # Se era un contatto speciale viene modificata la sua voce lì tra gli speciali,
    # sennò si modifica quella tra i contatti normali
    if special:
      self.rubrica['Contatti Speciali'][id_contatto] = selected
    else:
      self.rubrica['Contatti'][id_contatto] = selected
    return self.rubrica

  def _multiselector(self, scelte, scelte_riformattate):
    """
    Funzione per selezionare ed eliminare più contatti contemporaneamente
    Input:
      scelte (list): gli id degli utenti
      scelte_riformattate (list): gli id degli utenti scritti senza caratteri speciali per l'interfaccia utente
    """

    # Richiedo quali elementi si voglia selezionare
    self._pulisci_schermo()
    messaggio = "Seleziona contatti:"
    scelte_disponibili = [f'{k}.{scelte_riformattate[k]}' for k in range(len(scelte))]
    indices = self._checkbox(messaggio, scelte_disponibili)

    # Traduco le scelte da interfaccia utente in id utenti

    scelte_selezionate = [scelte[k] for k in indices]

    # Chiedo all'utente se voglia eliminarli o meno
    query = self._menu('Cosa vuoi fare?', ['Indietro','Elimina tutti'])
    # Elimina tutti (scelta indice 1)
    if query == 1:
      # se vuole eliminarli cancello i contatti uno per volta e restituisco un messaggio di fine
      for element in scelte_selezionate:
        self._delete_contact(element)
      return 'Contatti Eliminati!'
    # Sennò restituisco None
    else:
      return None

  def _pin_unpin(self, scelte, scelte_riformattate):
    """
    Funzione per pinnare o unpinnare i contatti speciali
    Input:
      pinned (list): id utente dei contatti speciali già pinnati
      unpinned (list): id utente dei contatti non pinnati
      pinned_reformat (list): id utente dei contatti speciali riformattato per l'interfaccia utente togliendo i caratteri speciali
      unpinned_reformat (list): id udente dei contatti non pinnati riformattati per l'interfaccia utente
    """

    # Creo le scelte per il menù, considerando gli id utente
    self._pulisci_schermo()
    n_pinned = len(self.rubrica['Contatti Speciali'].keys())
    pinned = scelte[:n_pinned]
    unpinned = scelte[n_pinned:]
    pinned_reformat = scelte_riformattate[:n_pinned]
    unpinned_reformat = scelte_riformattate[n_pinned:]

    # Creo le opzioni, facendo in modo da visualizzare sia i contatti che già sono pinnati che quelli che non lo sono
    # Quelli pinnati verranno mostrati come già selezionati
    opzioni_pinned = [{'name': f'{k}. {pinned_reformat[k]}', 'value': f'{k}. {pinned_reformat[k]}', 'enabled': True} for k in range(len(pinned_reformat))]
    opzioni_unpinned = [{'name': f'{k + len(opzioni_pinned)}. {unpinned_reformat[k]}', 'value': f'{k + len(opzioni_pinned)}. {unpinned_reformat[k]}', 'enabled': False} for k in range(len(unpinned_reformat))]
    scelte_disponibili = opzioni_pinned + opzioni_unpinned

    # Creo il checkbox per fare selezionare gli utenti da pinnare o unpinnare
    messaggio = "Seleziona contatti da pinnare (usa la Barra Spaziatrice per selezionare, Invio per confermare):"
    indices = self._checkbox(messaggio, scelte_disponibili)

    # Traduco le scelte
    # li mappo nella lista degli id
    new_pinned = [scelte[k] for k in indices]

    # Se si sta facendo girare il codice su notebook controllo i contatti che prima erano pinnati. Questa parte di codice viene utilizzata perchè il checkbox di inquirer ragiona per dizionari e restituisce solo i valori delle scelte
    # che hanno 'enabled' = True, mentre noi su notebook ragioniamo per liste
    if self._isjupyter:
      for k in range(len(pinned_reformat)):
        # se il contatto pinnato è stato riselezionato allora lo rimuovo dai nuovi pinnati
        if k in indices:
          new_pinned.remove(scelte[k])
        # Se invece non era presente tra i vecchi pinnati, lo aggiungo ai nuovi
        else:
          new_pinned.append(scelte[k])

    # aggiorno i campi della rubrica, spostando i contatti dalla sezione dei contatti speciali a quelli normali e viceversa
    for contatto in unpinned:
      if contatto in new_pinned:
        self.rubrica['Contatti Speciali'][contatto] = copy.deepcopy(self.rubrica['Contatti'][contatto])
        del self.rubrica['Contatti'][contatto]
    for contatto in pinned:
      if contatto in new_pinned:
        continue
      else:
        self.rubrica['Contatti'][contatto] = copy.deepcopy(self.rubrica['Contatti Speciali'][contatto])
        del self.rubrica['Contatti Speciali'][contatto]
    return 'Contatti Fissati'

  def _details(self, scelta_utente):
    """
    Funzione per visualizzare le informazioni su un contatto e nel caso modificarlo o eliminarlo
    Input:
      scelte: lista degli id contatti
      scelte_riformattate: lista degli id contatti riformattati per l'interfaccia
      scelta_utente: il contatto selezionato dall'utente dall'interfaccia
    """

    # Mostro le informazioni di contatto
    self._pulisci_schermo()
    try:
      print(Contact(self.rubrica['Contatti'][scelta_utente]))
    except KeyError:
      print(Contact(self.rubrica['Contatti Speciali'][scelta_utente]))

    # Faccio scegliere all'utente cosa fare
    scelta_contatto = self._menu('Cosa vuoi fare?', ['Modifica', 'Elimina', 'Esci'])

    # Modifica (scelta indice 0)
    if scelta_contatto == 0:
      self.rubrica = self._modify_contact(scelta_utente)
      return 'Contatto Modificato'

    # Elimina (scelta indice 1)
    elif scelta_contatto == 1:
      self._delete_contact(scelta_utente)
      return 'Contatto Eliminato'

    # Fine
    else:
      return None

  def _search_by_name(self):
    """
    Funzione per la ricerca contatto per nome
    Input
      scelte: lista degli id contatti
      scelte_riformattate: lista degli id contatti riformattati per l'interfaccia
    """

    # Faccio inserire il nome utente
    nome_utente = input('Inserisci il nome del contatto: ')

    lista_risultati = []
    id_utenti = []
    end = len(nome_utente)
    # Cerco tutti i contatti aventi ciò che è stato inserito dall'utente nella query all'inizio

    # Scansiono prima i contatti speciali
    for id_utente, contatto in self.rubrica['Contatti Speciali'].items():
      if nome_utente.lower() in contatto['Nome'].lower()[:end]:
        id_utenti.append(id_utente)
        lista_risultati.append(contatto['Nome'] + ' ' + contatto['Cognome'])

    # Scansiono anche quelli non speciali
    for id_utente, contatto in self.rubrica['Contatti'].items():
      if nome_utente.lower() in contatto['Nome'].lower()[:end]:
        id_utenti.append(id_utente)
        lista_risultati.append(contatto['Nome'] + ' ' + contatto['Cognome'])

    lista_risultati = [f'{lista_risultati[k]}' for k in range(len(lista_risultati))]
    return id_utenti, lista_risultati

  def _search_by_surname(self):
    """
    Funzione per la ricerca contatto per cognome
    Input
      scelte: lista degli id contatti
      scelte_riformattate: lista degli id contatti riformattati per l'interfaccia
    """
    # Faccio inserire il nome utente
    nome_utente = input('Inserisci il cognome del contatto: ')
    end = len(nome_utente)
    # Cerco tutti i contatti aventi ciò che è stato inserito dall'utente nella query all'inizio

    lista_risultati = []
    id_utenti = []
    end = len(nome_utente)
    # Scansiono prima i contatti speciali
    for id_utente, contatto in self.rubrica['Contatti Speciali'].items():
      if nome_utente.lower() in contatto['Cognome'].lower()[:end]:
        id_utenti.append(id_utente)
        lista_risultati.append(contatto['Nome'] + ' ' + contatto['Cognome'])

    # Scansiono anche quelli non speciali
    for id_utente, contatto in self.rubrica['Contatti'].items():
      if nome_utente.lower() in contatto['Cognome'].lower()[:end]:
        id_utenti.append(id_utente)
        lista_risultati.append(contatto['Nome'] + ' ' + contatto['Cognome'])
    lista_risultati = [f'{lista_risultati[k]}' for k in range(len(lista_risultati))]
    return id_utenti, lista_risultati

  def _search_contact(self):
    """
    Funzione wrapper per la ricerca dei contatti
    """

    while True:
      self._pulisci_schermo()

      # Richiedo all'utente come vuole effettuare la ricerca
      scelta = self._menu('Come vuoi effettuare la ricerca?', ['Cerca per nome', 'Cerca per cognome', 'Indietro'])

      # Ricerca per nome (scelta indice 0)
      if scelta == 0:
        id_utenti, lista_risultati = self._search_by_name()

      # Ricerca per cognome (scelta indice 1)
      elif scelta == 1:
        id_utenti, lista_risultati = self._search_by_surname()

      #Esci
      else:
        return None

      # Se si è effettuata una ricerca, viene mostrata la nuova lista contatti filtrata e si possono fare operazioni su di essi
      while True:
        self._pulisci_schermo()
        scelta = self._menu('Seleziona un contatto', ['Indietro'] + lista_risultati)
        if scelta == 0:
          break
        else:
          index = scelta - 1
          id_utente = id_utenti[index]
          self._details(id_utente)
          break

  def _selector(self):
    """
    Selettore per la rubrica. Da qui l'utente può selezionare i contatti, modificarli, cancellarli o aggiungerne di nuovi.
    """

    # Aggiungo un loop infinito per il menù che si chiude solo quando l'utente non sceglie 'Chiudi Rubrica'
    while True:
      self._pulisci_schermo()
      pinned = list(self.rubrica['Contatti Speciali'].keys())
      unpinned = list(self.rubrica['Contatti'].keys())

      altre_scelte = ['Indietro', 'Nuovo Contatto', 'Cerca Contatto', 'Seleziona Contatti', 'Aggiungi/Rimuovi Contatti Speciali']

      # Ordino i contatti in ordine alfabetico per l'interfaccia utente, mantenendo l'ordine dei nomi e cognomi
      # uguale a quello degli ID
      if len(pinned) != 0:
        pinned_reformat = [contatto['Nome'] + ' ' + contatto['Cognome'] for id_utente, contatto in self.rubrica['Contatti Speciali'].items()]
        pinned_reformat, pinned = list(zip(*sorted(zip(pinned_reformat, pinned))))
      else:
        pinned_reformat = []
      if len(unpinned) != 0:
        unpinned_reformat = [contatto['Nome'] + ' ' + contatto['Cognome'] for id_utente, contatto in self.rubrica['Contatti'].items()]
        unpinned_reformat, unpinned = list(zip(*sorted(zip(unpinned_reformat, unpinned))))
      else:
        unpinned_reformat = []

      # Mostro le scelte mettendo in alto prima i contatti pinnati
      scelte = list(pinned) + list(unpinned)

      # Creo la lista da mostrare all'utente
      scelte_riformattate = list(pinned_reformat) + list(unpinned_reformat)
      # Apro il menù della rubrica
      scelta_utente = self._menu('Rubrica\n-----------------------', altre_scelte + scelte_riformattate)

      # se scelgo Indietro (scelta indice 0) torno al menù principale
      if scelta_utente == 0:
        return 'A presto'

      # se scelgo Nuovo Contatto (scelta indice 1) attivo il metodo add_contact
      elif scelta_utente == 1:
        try:
          info_di_contatto = self._add_contact()
          id_contatto, nuovo_contatto = info_di_contatto

        # Se il contatto esiste già stampo le sue informazioni di contatto
        except (ValueError, KeyError):
          continue

        # Se ho aggiunto il contatto aggiorno la lista
        scelte.append(id_contatto)
        scelte_riformattate.append(nuovo_contatto)
        continue

      # Se scelgo Cerca Contatto (scelta indice 2) attivo il metodo corrispondente
      elif scelta_utente == 2:
        self._search_contact()

      # Seleziona Contatto attiva il metodo corrispondente (scelta indice 3)
      elif scelta_utente == 3:
        self._multiselector(scelte, scelte_riformattate)

      # Aggiung/Rimuovi contatti speciali (scelta indice 4), serve a pinnare i contatti
      elif scelta_utente == 4:
        self._pin_unpin(scelte, scelte_riformattate)

      # se scelgo un contatto qualsiasi posso modificarlo o eliminarlo
      else:
        index = scelta_utente - 5
        id_utente = scelte[index]
        self._details(id_utente)

  def _export_json(self):
    """
    Funzione per salvare la rubrica in un file json. Questa funzione si attiva ogni volta che chiudo il programma con Esci
    """

    # Creo la cartella data nella cartella di lavoro
    makedirs('./data', exist_ok = True)

    # salvo i dati in formato json
    with open('./data/Rubrica.json', 'w', encoding = 'utf-8') as fp:
      json.dump(self.rubrica, fp, indent = 4)
    return None

  def _import_json(self):
    """
    Funzione per l'importazione di rubriche precedentemente create. Questa funzione si attiva sempre all'avvio
    """

    # Carico il file in formato json
    with open('./data/Rubrica.json', 'r', encoding = 'utf-8') as fp:
      self.rubrica = json.load(fp)
    return None

