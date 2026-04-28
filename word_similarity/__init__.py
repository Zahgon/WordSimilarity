# -*- coding: utf-8 -*-
__author__ = 'commissar'

import logging
import math
import os

log = logging.getLogger("WordSimilarity")


class SimilarBase(object):
    def __init__(self):

        self._data = {}  # keyä¸ºè¯�ï¼Œvalueä¸ºlist,äº”å±‚ç¼–ç �ï¼Œ
        self._code_tree = {}    # äº”å±‚ç¼–ç �æ ‘ï¼Œkeyä¸ºæ¯�å±‚çš„å��ç§°ã€‚valueä¸º[dict],

        t_cur_path = os.path.dirname(os.path.realpath(__file__))
        t_cilin_path = os.path.realpath(os.path.join(t_cur_path, os.pardir, "data", "cilin_ex.txt"))

        self._load_cilin(t_cilin_path)
        pass

    @classmethod
    def _parse_code(cls, c):
        """
        å°†ç¼–ç �æŒ‰å±‚æ¬¡ç»“æž„åŒ–
        Aa01A01=
        ç¬¬ä¸‰å±‚å’Œç¬¬äº”å±‚æ˜¯ä¸¤ä¸ªæ•°å­—è¡¨ç¤º
        ç¬¬ä¸€ã€�äºŒã€�å››å±‚åˆ†åˆ«æ˜¯ä¸€ä¸ªå­—æ¯�
        æœ€å�Žä¸€ä¸ªå­—ç¬¦ç”¨æ�¥åŽ»åˆ†æ‰€æœ‰å­—ç¬¦ç›¸å�Œçš„æƒ…å†µ
        """
        pass
    
    def _load_cilin(self, file_path):

        '''
        åŠ è½½è¯�æž—æ•°æ�®ã€‚
        :return:
        '''
        pass


class WordSimilarity2010(SimilarBase):
    '''
        æœ¬ç±»æ ¹æ�®ä¸‹é�¢çš„è®ºæ–‡æ–¹æ³•ï¼š
        åŸºäºŽå�Œä¹‰è¯�è¯�æž—çš„è¯�è¯­ç›¸ä¼¼åº¦è®¡ç®—æ–¹æ³•ï¼Œç”°ä¹…ä¹�, èµµ è”š(ä¸œåŒ—å¸ˆèŒƒå¤§å­¦ è®¡ç®—æœºç§‘å­¦ä¸Žä¿¡æ�¯æŠ€æœ¯å­¦é™¢, é•¿æ˜¥ 130117 )
        è®¡ç®—ä¸¤ä¸ªå�•è¯�æ‰€æœ‰ç¼–ç �ç»„å�ˆçš„ç›¸ä¼¼åº¦ï¼Œå�–æœ€å¤§çš„ä¸€ä¸ª
    '''

    def __init__(self):
        super(WordSimilarity2010, self).__init__()
        self.a = 0.65
        self.b = 0.8
        self.c = 0.9
        self.d = 0.96
        self.e = 0.5
        self.f = 0.1
        self.degree = 180
        self.PI = math.pi

    def similarity(self, w1, w2):
        '''
        åˆ¤æ–­ä¸¤ä¸ªè¯�çš„ç›¸ä¼¼æ€§ã€‚
        :param w1: [string]
        :param w2: [string]
        :return: [float]0~1ä¹‹é—´ã€‚
        '''
        pass

    def sim_by_code(self, c1, c2):
        """
        æ ¹æ�®ç¼–ç �è®¡ç®—ç›¸ä¼¼åº¦
        """
        pass

    def sim_formula(self, coeff, n, k):
        """
        è®¡ç®—ç›¸ä¼¼åº¦çš„å…¬å¼�ï¼Œä¸�å�Œçš„å±‚ç³»æ•°ä¸�å�Œ
        """
        pass

    def get_common_layer(self, ca, cb):
        '''
        è¿”å›žç›¸åº”çš„layerå±‚
        :param ca:     [list(str)] åˆ†è§£å�Žçš„ç¼–ç �ã€‚
        :param cb:     [list(str)] åˆ†è§£å�Žçš„ç¼–ç �ã€‚
        :return:   [list(str)]åˆ—è¡¨ä»£è¡¨ç›¸åº”çš„æ ¹ç¼–ç �ã€‚
        '''
        pass



    def get_k(self, c1, c2):
        """
        è¿”å›žä¸¤ä¸ªç¼–ç �å¯¹åº”åˆ†æ”¯çš„è·�ç¦»ï¼Œç›¸é‚»è·�ç¦»ä¸º1
        """
        pass

    def get_n(self, common_layer):
        '''
        è¿”å›žç›¸åº”ç»“ç‚¹ä¸‹æœ‰å¤šå°‘ä¸ªå�Œçº§å­�ç»“ç‚¹ã€‚
        :param common_layer:    [listr(str)]ç›¸å�Œçš„ç»“ç‚¹ã€‚
        :return:    int
        '''
        pass
