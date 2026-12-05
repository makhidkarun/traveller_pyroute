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

    def test_trade_zone_subset_1(self):
        source = self.unpack_filename('DeltaFiles/Zarushagar.sec')

        delta = DeltaDictionary()
        for src in [source]:
            sector = SectorDictionary.load_traveller_map_file(src)
            delta[sector.name] = sector
        result, msg = delta.is_well_formed()
        self.assertTrue(result, msg)

        trade_zones = ['-', 'A']

        nu_delta = delta.trade_zone_subset(trade_zones)

        result, msg = nu_delta.is_well_formed()
        self.assertTrue(result, msg)
        self.assertEqual(trade_zones, nu_delta.trade_zone_list())

    def test_trade_zone_subset_2(self):
        source = self.unpack_filename('DeltaFiles/Dagudashaag-spiked.sec')

        delta = DeltaDictionary()
        for src in [source]:
            sector = SectorDictionary.load_traveller_map_file(src)
            delta[sector.name] = sector
        result, msg = delta.is_well_formed()
        self.assertTrue(result, msg)
        self.assertEqual(561, delta.lines_count)
        delta_set = set(delta.lines)
        self.assertEqual(560, len(delta_set))

        trade_zones = ['A']

        nu_delta = delta.trade_zone_subset(trade_zones)

        result, msg = nu_delta.is_well_formed()
        self.assertTrue(result, msg)
        self.assertEqual(trade_zones, nu_delta.trade_zone_list())
        self.assertEqual(77, nu_delta.lines_count)
        nu_delta_set = set(nu_delta.lines)
        self.assertEqual(76, len(nu_delta_set))
