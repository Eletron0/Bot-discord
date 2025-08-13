def heure(lst):
    nb_h = 0
    nb_voc = 0
    for i in lst:
        nb_h += i
        nb_voc += 1
    return f"Nombre d'heure : {nb_h}h, Nombre de Voc : {nb_voc}"

def minutes(lst):
    nb_m = 0
    nb_voc = 0
    for i in lst:
        nb_m += i
        nb_voc += 1
    nb_m1 = nb_m
        
    # Calcul reste des minutes
    for i in range(nb_m//60):
        nb_m -= 60
        
    return f"Nombre de minutes : {nb_m1}min (en heure : {nb_m1//60}h et {nb_m} min) , Nombre de Voc : {nb_voc}"

def message_mois(ancien_msg):
    lst_perso = ['Fab', 'Alex', 'Lorenzo', 'Nolan', 'Flo', 'Gabin', 'Quentin']
    ret = []
    msg_actu = 0
    msg_actu2 = 0
    for i in range(7):
        
        if lst_perso[i] == 'Lorenzo' or lst_perso[i] == 'Fab' or lst_perso[i] == 'Alex':
            msg_actu2 = int(input(f"Bon attends met le second compte de {lst_perso[i]} en premier : "))
            if lst_perso[i] == 'Lorenzo':
                msg_actu2 += 1941

        msg_actu = int(input(f"Oh glomon entre combien il a écrit {lst_perso[i]} : "))
        ret.append(msg_actu + msg_actu2)
        msg_actu2 = 0
    
    nb_tot = int(input('Ducoup combien de msg au total bg ? : '))
    
    diff = []
    for i in range(len(ret)):
        diff.append(ret[i] - ancien_msg[i])
        
    return f"Fab: {ret[0]} +{diff[0]}  Alex: {ret[1]} +{diff[1]} Lorenzo: {ret[2]} +{diff[2]} Nolan: {ret[3]} +{diff[3]} Flo: {ret[4]} +{diff[4]} Gabin: {ret[5]} +{diff[5]} Quentin: {ret[6]} +{diff[6]}, {nb_tot} +{nb_tot - ancien_msg[-1]}"

msg_FEVRIER = [8794, 8212, 7560, 737, 834, 368, 251, 28533]
msg_AVRIL = [8973, 8402, 7732, 886, 835, 369, 256, 29881]
msg_MAI = [9114, 8578, 8127, 929, 955, 369, 257, 30592]
msg_JUIN = [9360, 8738, 8339, 1008, 1024, 369, 257, 31363]
msg_JUILLET = [9675, 9007, 8693, 1055, 1041, 378, 289, 32406]
