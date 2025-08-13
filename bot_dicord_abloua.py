from random import *
from mot_bots import *

mot_moyen = repr()

class bot_discord:
    def __init__(self):
        self.msg_coder = ''
        self.mot = []
        self.alphabet = 'abcdefghijklmnopqrstuvwxyz'
        
    def jeudiscord(self, diff):
        self.msg_coder = ''
        compt = 0 # Variable afin qu'il y ait un nombre fini de mot a trouver
        if diff == 'facile':
            mot_simple = repr()
            while compt < 5:
                switch = randint(0,20)
                if switch != 7:
                    self.msg_coder += choice(self.alphabet)
                    
                if switch == 7 and not compt >= 5:
                    compt += 1
                    self.mot.append(choice(mot_simple))
                    self.msg_coder += self.mot[-1]
                    
                if len(self.msg_coder) >= 300:
                    break
            
            for _ in range(randint(30, 50)):
                self.msg_coder += choice(self.alphabet)
                    
        print(self.msg_coder)
    
    def indice(self):
        return 'Voici les {0} mots a trouver : {1}'.format(len(self.mot) , str(self.mot))
    
    def trouver(self):
        """Retourne le message avec les mots trouvés en vert."""
        message_modifie = self.msg_coder
        for mot in self.mot:
            mot = str(mot)
            if mot in message_modifie:
                message_modifie = message_modifie.replace(mot, f"**{mot}**")
        return message_modifie
        
        
                    
        '''        
        if diff == 'moyen':
            mot_moyen = repr()
        
        if diff == 'dur':
            mot_dur = repr()
            '''
