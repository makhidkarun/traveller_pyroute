"""
Created on Dec 05, 2026

@author: CyberiaResurrection
"""
from PyRoute.DeltaDebug.DeltaDictionary import DeltaDictionary, SectorDictionary
from PyRoute.Inputs.ParseStarInput import ParseStarInput
from Tests.baseTest import baseTest


class testTradeZoneSubset(baseTest):

    def setUp(self):
        ParseStarInput.deep_space = {}

    def test_trade_zone_list(self):
        source = self.unpack_filename('DeltaFiles/Zarushagar.sec')

        delta = DeltaDictionary()
        for src in [source]:
            sector = SectorDictionary.load_traveller_map_file(src)
            delta[sector.name] = sector
        result, msg = delta.is_well_formed()
        self.assertTrue(result, msg)

        expected = ['-', 'A', 'R']
        actual = delta.trade_zone_list()
        self.assertEqual(expected, actual)
