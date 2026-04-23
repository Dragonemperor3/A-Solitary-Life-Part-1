from modloader import modast, modinfo
from modloader.modclass import Mod, loadable_mod
import jz_magmalink as ml

@loadable_mod
class AWSWMod(Mod):
    name = "A Solitary Life - Part I"
    version = "1.0.0"
    author = "DragonEmperor"
    dependencies = ["MagmaLink", "A Solitary Mind"]

    def mod_load(self):
        ml.find_label("eck_naomi_credits_best") \
            .search_if("ecknaomisecretscene and naomiromance > 50 and naomi5stay", depth=700).branch() \
            .search_say("Yeah. Even going there early in the morning didn't help.").hook_to("wake_up") 
        #requires secret scene to get this post credits dialogue to hook up to

    def mod_complete(self):
        pass