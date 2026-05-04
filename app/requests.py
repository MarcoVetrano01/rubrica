from checkers import Validator
class Request:
  """
  Questa classe contiene tutte le funzioni per la richiesta di dati da tastiera
  """
  @staticmethod
  def _request_id():
    """
    Funzione per la richiesta di un contatto da tastiera
    Ritorna
      nome (str): il nome del contatto
      cognome (str): il cognome del contatto
    oppure
    """
    # Richiedo il nome da tastiera
    nome = input('Inserire nome contatto: ')

    # se l'utente mette exit allora il programma si blocca e ritorna None
    if Validator._exit(nome):
      nome = None
      cognome = None
      return nome, cognome

    # Richiedo il cognome e anche qui se l'utente mette exit, il codice si blocca ritornando None
    cognome = input('Cognome contatto: ')
    if Validator._exit(cognome):
      nome = None
      cognome = None
      return nome, cognome

    return nome, cognome

  @staticmethod
  def _request_cell():
    """
    Funzione per la richiesta di un contatto da tastiera
    Ritorna
      cell (str): il numero di cellulare del contatto
    """
    # Inserimento numero di cellulare
    valid_info = False
    while not valid_info:
      cell = input('Numero di cellulare: ')
      # Controllo che il numero sia valido
      valid_info = Validator._is_valid_cell_number(cell)

      # Se il numero non è valido ma è exit il programma si blocca, sennò continua all'infinito finchè non si da un numero
      # valido in input
      if not valid_info:
        if Validator._exit(cell):
          return None
        else:
          print('Numero di cellulare non valido, riprova')
    return cell

  @staticmethod
  def _request_email():
    """
    Funzione per la richiesta dell'email da tastiera (opzionale)
    Ritorna:
      email (str or NoneType): l'indirizzo email del contatto o None (se non viene inserito nulla)
    """
    valid_info = False
    while not valid_info:
      # Richiede l'email da tastiera
      email = input('Inserire indirizzo E-mail (opzionale): ')

      # Se si inserisce exit, il codice si blocca
      if Validator._exit(email):
        return email

      # Se non si inserisce nulla si salta il campo
      if len(email) == 0:
        email = None
        valid_info = True

      # Se invece l'email non è nè vuota nè exit, se ne controlla la validità. Finchè il campo non è valido
      # si reitera la richiesta
      else:
        valid_info = Validator._is_valid_email(email)
        if not valid_info:
          print('E-mail non valida, riprova')
    return email

  @staticmethod
  def _request_phone_number():
    """
    Funzione per la richiesta di un numero di telefono fisso da tastiera (opzionale)
    Ritorna:
      fisso (str or NoneType): il numero di telefono fisso del contatto o None (se non viene inserito nulla)
    """

    valid_info = False
    while not valid_info:
      # Si richiede il numero da tastiera
      fisso = input('Inserire numero fisso (opzionale): ')

      # Se non si inserisce nulla si salta il campo
      if len(fisso) == 0:
        fisso = None
        valid_info = True

      # Se si inserisce exit si blocca il codice in automatico
      elif Validator._exit(fisso):
        return fisso

      # Se invece si inserisce qualcos'altro, si controlla la validità del numero e si reitera il codice
      # finchè il numero non è valido
      else:
        valid_info = Validator._is_valid_phone_number(fisso)
        if not valid_info:
          print('Numero non valido, riprova')
    return fisso
