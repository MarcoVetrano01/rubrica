import string

class Validator:
  """
  Classe contenente tutte le funzione per i controlli. Siccome la classe in se è per se non ha bisogno dell'attributo self, non do neanche un __init__ e utilizzo il decoratore
  @staticmethod per utilizzare i metodi senza utilizzare il self
  """

  @staticmethod
  def _isjupyter():
    """
    This function checks whether the code is running on terminal or a notebook
    """
    try:
      isjupyter = get_ipython().__class__.__name__
      # Se isjupyter è uno dei due tra Shell e ZMQInteractiveShell il codice sta girando su colab o su un notebook locale
      if isjupyter == 'Shell' or isjupyter == 'ZMQInteractiveShell':
        return True
      # Se ottengo errore o altro allora sono su terminale
      else:
        return False

    except NameError:
      return False

  @staticmethod
  def _is_valid_contact_name(nome, cognome):
    """
    Controlla che il nome utente non sia vuoto
    """
    return (len(nome) > 0 or len(cognome) > 0)

  @staticmethod
  def _is_valid_cell_number(cellulare):
    """
    Controlla che il numero di cellulare sia valido

    Input:
      cellulare (str): numero di cellulare di cui controllare la validità
    """
    # Controllo che il numero di cellulare sia composto solo da numeri
    # Controllo che abbia un numero di cifre valido
    return cellulare.isdigit() and len(cellulare) == 10


  @staticmethod
  def _is_valid_phone_number(fisso):
    """
    Controlla che il numero di fisso sia valido

    Input:
      fisso (str): numero di fisso di cui controllare la validità (lunghezza compresa tra 8 e 11 cifre)
    """

    # Controllo che il numero di telefono fisso sia composto solo da numeri e che la sua lunghezza sia valida
    # Controllo che il numero di cifre sia valido per un numero fisso italiano
    return fisso.isdigit() and (8 <= len(fisso) <= 11)


  @staticmethod
  def _check_username(user):
    """
    Data un'email in formato user@provider.dominio, questa funzione
    Controlla se la parte user dell'email è valida

    Input:
      user (str): parte prima della @ nell'email
    Ritorna:
      bool
    """
    # Controllo che la parte user contenga dei caratteri
    if not user:
      return False

    # Controllo che tutti i caratteri siano lettere, numeri o al massimo trattini o punti
    valid_chars = set(string.ascii_letters + string.digits + '-_.')
    return all(char in valid_chars for char in user)

  @staticmethod
  def _check_provider(provider):
    """
    Data un'email in formato user@provider.dominio, questa funzione
    Controlla che il provider dell'email sia valido

    Input:
      provider (str): parte dopo la @
    Ritorna:
      is_valid (bool)
    """
    return provider.isalpha() and provider.islower()

  @staticmethod
  def _check_domain(domain):
    """
    Data un'email in formato user@provider.dominio, questa funzione
    Controlla che il dominio sia valido

    Input:
      domain (str): dominio dell'email

    Ritorna:
      bool
    """
    is_valid = True

    # Controllo che tutte le lettere siano minuscole
    # Se una delle lettere non è minuscola o se il dominio ha meno di due lettere o più di 3 allora non è valido
    return domain.isalpha() and domain.islower() and (2 <= len(domain) <= 3)

  @staticmethod
  def _is_valid_email(email):
    """
    Controlla che un'email abbia il formato corretto

    Input:
      email (str): email su cui effettuare il controllo
    Ritorna:
      bool
    """

    is_valid = True
    # Controllo che l'email abbia il formato user@provider.dominio
    try:
      # divido l'indirizzo in user, provider e dominio (data email in formato user@provider.dominio)
      user, provider_domain = email.split('@')
      provider, domain = provider_domain.split('.')
    except ValueError:
      # Se qualcosa va storto perchè ci sono più pezzi allora l'email non è valida
      return False

    # Controllo che il nome utente non abbia caratteri non validi al suo interno
    user_valid = Validator._check_username(user)

    # Controllo che anche il dominio abbia solo caratteri validi al suo interno
    provider_valid = Validator._check_provider(provider)

    # Controllo la validità del dominio
    domain_valid = Validator._check_domain(domain)
    # Ritorno un booleano
    return (user_valid and provider_valid and domain_valid)

  @staticmethod
  def _exit(variable):
    """
    Funzione per uscire da una richiesta di dati da tastiera
    Input:
      variable (str): input dell'utente da controllare
    Ritorna:
      True or False (bool): se la variabile è 'exit' restituisce True e blocca la richiesta
    """

    return variable == 'exit'
