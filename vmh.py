import urllib.parse

import requests
import pickle

class VMH:

    def _get(self, endpoint, params=None, caching=True):
        if params is None:
            params = {}
        suffix = urllib.parse.urlencode(params)
        endpoint_suffix = f"{endpoint}?{suffix}"
        url = f"https://www.vmh.life/_api/{endpoint_suffix}"
        cache_fname = endpoint_suffix.replace("/", "")
        cache_fpath = f"cache/{cache_fname}.p"
        try:
            r = pickle.load(open(cache_fpath, "rb"))
            return r
        except FileNotFoundError:
            r = requests.get(url).json()
            pickle.dump(r, open(cache_fpath, "wb"))
            return r

    def _list(self, endpoint, params=None):
        if params is None:
            params = {}

        page = 1
        concat = []
        while True:
            r = self._get(endpoint, {
                **params,
                page: page
            })
            concat += r["results"]
            if r["next"] is None:
                return concat

    def diets(self):
        return self._list("diets/")

    def diet_flux(self, diet):
        diet_name = diet["name"]
        return self._list("dietflux/", params={
            "page_size": 100,
            "diet": diet_name
        })


vmh = VMH()
