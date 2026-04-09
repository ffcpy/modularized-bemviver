from utils.utils import *
from sections.ident import *
from sections.an_creat import *
from sections.school import *
from professionals import neuro, psico, fono, t_o, nutri, psipeda, psimot, a_t, musico
from sections.ling_comunic import*
from menu import *


anamnese ={}
def run(anamnese):
    init_menu()
    child_ident(anamnese)
    parents_id(anamnese)
    school_info(anamnese)
    historical_school(anamnese)
    diagnostic(anamnese)
    birth(anamnese)
    neuro_dsnv_histc(anamnese)
    psiqui(anamnese)
    neuro(anamnese)
    psico(anamnese)
    fono(anamnese)
    t_o(anamnese)
    nutri(anamnese)
    psipeda(anamnese)
    psimot(anamnese)
    a_t(anamnese)
    musico(anamnese)
    ling_and_comunic(anamnese)
    behavior(anamnese)
    activity(anamnese)
    sleep_routine(anamnese)
    food(anamnese)
    higyene(anamnese)
    family_hist(anamnese)
    day_rout(anamnese)
    parents_job(anamnese)
    objetives(anamnese)
    obs(anamnese)
    sug_enc(anamnese)
    finish(anamnese)
    save_tksgod(anamnese)








