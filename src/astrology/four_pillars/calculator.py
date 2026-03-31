from lunar_python import Solar, Lunar, EightChar

# Data Mappings
HEAVENLY_STEMS = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
HEAVENLY_STEMS_VN = ['Giáp', 'Ất', 'Bính', 'Đinh', 'Mậu', 'Kỷ', 'Canh', 'Tân', 'Nhâm', 'Quý']
EARTHLY_BRANCHES = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']
EARTHLY_BRANCHES_VN = ['Tý', 'Sửu', 'Dần', 'Mão', 'Thìn', 'Tỵ', 'Ngọ', 'Mùi', 'Thân', 'Dậu', 'Tuất', 'Hợi']

FIVE_ELEMENTS_MAP = {
    '甲': 'Mộc', '乙': 'Mộc', '丙': 'Hỏa', '丁': 'Hỏa', '戊': 'Thổ', 
    '己': 'Thổ', '庚': 'Kim', '辛': 'Kim', '壬': 'Thủy', '癸': 'Thủy'
}

YIN_YANG_MAP = {
    '甲': '+', '乙': '-', '丙': '+', '丁': '-', '戊': '+',
    '己': '-', '庚': '+', '辛': '-', '壬': '+', '癸': '-'
}

# Thập Thần calculation logic (Standard)
TEN_GODS_MAP = {
    ('Mộc', 'Mộc'): ('Tỷ', 'Kiếp'),
    ('Mộc', 'Hỏa'): ('Thực', 'Thương'),
    ('Mộc', 'Thổ'): ('Thiên Tài', 'Chính Tài'),
    ('Mộc', 'Kim'): ('Thất Sát', 'Chính Quan'),
    ('Mộc', 'Thủy'): ('Thiên Ấn', 'Chính Ấn'),
    
    ('Hỏa', 'Hỏa'): ('Tỷ', 'Kiếp'),
    ('Hỏa', 'Thổ'): ('Thực', 'Thương'),
    ('Hỏa', 'Kim'): ('Thiên Tài', 'Chính Tài'),
    ('Hỏa', 'Thủy'): ('Thất Sát', 'Chính Quan'),
    ('Hỏa', 'Mộc'): ('Thiên Ấn', 'Chính Ấn'),
    
    ('Thổ', 'Thổ'): ('Tỷ', 'Kiếp'),
    ('Thổ', 'Kim'): ('Thực', 'Thương'),
    ('Thổ', 'Thủy'): ('Thiên Tài', 'Chính Tài'),
    ('Thổ', 'Mộc'): ('Thất Sát', 'Chính Quan'),
    ('Thổ', 'Hỏa'): ('Thiên Ấn', 'Chính Ấn'),
    
    ('Kim', 'Kim'): ('Tỷ', 'Kiếp'),
    ('Kim', 'Thủy'): ('Thực', 'Thương'),
    ('Kim', 'Mộc'): ('Thiên Tài', 'Chính Tài'),
    ('Kim', 'Hỏa'): ('Thất Sát', 'Chính Quan'),
    ('Kim', 'Thổ'): ('Thiên Ấn', 'Chính Ấn'),
    
    ('Thủy', 'Thủy'): ('Tỷ', 'Kiếp'),
    ('Thủy', 'Mộc'): ('Thực', 'Thương'),
    ('Thủy', 'Hỏa'): ('Thiên Tài', 'Chính Tài'),
    ('Thủy', 'Thổ'): ('Thất Sát', 'Chính Quan'),
    ('Thủy', 'Kim'): ('Thiên Ấn', 'Chính Ấn'),
}

HIDDEN_SOUNDS_MAP = {
    '甲子': 'Hải Trung Kim', '乙丑': 'Hải Trung Kim', '丙寅': 'Lư Trung Hỏa', '丁卯': 'Lư Trung Hỏa',
    '戊辰': 'Đại Lâm Mộc', '己巳': 'Đại Lâm Mộc', '庚午': 'Lộ Bàng Thổ', '辛未': 'Lộ Bàng Thổ',
    '壬申': 'Kiếm Phong Kim', '癸酉': 'Kiếm Phong Kim', '甲戌': 'Sơn Đầu Hỏa', '乙亥': 'Sơn Đầu Hỏa',
    '丙子': 'Giản Hạ Thủy', '丁丑': 'Giản Hạ Thủy', '戊寅': 'Thành Đầu Thổ', '己卯': 'Thành Đầu Thổ',
    '庚辰': 'Bạch Lạp Kim', '辛巳': 'Bạch Lạp Kim', '壬午': 'Dương Liễu Mộc', '癸未': 'Dương Liễu Mộc',
    '甲申': 'Tỉnh Tuyền Thủy', '乙酉': 'Tỉnh Tuyền Thủy', '丙戌': 'Ốc Thượng Thổ', '丁亥': 'Ốc Thượng Thổ',
    '戊子': 'Tích Lịch Hỏa', '己丑': 'Tích Lịch Hỏa', '庚寅': 'Tùng Bách Mộc', '辛卯': 'Tùng Bách Mộc',
    '壬辰': 'Trường Lưu Thủy', '癸巳': 'Trường Lưu Thủy', '甲午': 'Sa Trung Kim', '乙未': 'Sa Trung Kim',
    '丙申': 'Sơn Hạ Hỏa', '丁酉': 'Sơn Hạ Hỏa', '戊戌': 'Bình Địa Mộc', '己亥': 'Bình Địa Mộc',
    '庚子': 'Bích Thượng Thổ', '辛丑': 'Bích Thượng Thổ', '壬寅': 'Kim Bạch Kim', '癸卯': 'Kim Bạch Kim',
    '甲辰': 'Phúc Đăng Hỏa', '乙巳': 'Phúc Đăng Hỏa', '丙午': 'Thiên Hà Thủy', '丁未': 'Thiên Hà Thủy',
    '戊申': 'Đại Dịch Thổ', '己酉': 'Đại Dịch Thổ', '庚戌': 'Thoa Xuyến Kim', '辛亥': 'Thoa Xuyến Kim',
    '壬子': 'Tang Đố Mộc', '癸丑': 'Tang Đố Mộc', '甲寅': 'Đại Khê Thủy', '乙卯': 'Đại Khê Thủy',
    '丙辰': 'Sa Trung Thổ', '丁巳': 'Sa Trung Thổ', '戊午': 'Thiên Thượng Hỏa', '己未': 'Thiên Thượng Hỏa',
    '庚申': 'Thạch Lựu Mộc', '辛酉': 'Thạch Lựu Mộc', '壬戌': 'Đại Hải Thủy', '癸亥': 'Đại Hải Thủy'
}

HIDDEN_STEMS_MAP = {
    '子': {'癸': 10},
    '丑': {'己': 7, '癸': 2, '辛': 1},
    '寅': {'甲': 7, '丙': 2, '戊': 1},
    '卯': {'乙': 10},
    '辰': {'戊': 7, '乙': 2, '癸': 1},
    '巳': {'丙': 7, '戊': 2, '庚': 1},
    '午': {'丁': 7, '己': 3},
    '未': {'己': 7, '丁': 2, '乙': 1},
    '申': {'庚': 7, '壬': 2, '戊': 1},
    '酉': {'辛': 10},
    '戌': {'戊': 7, '辛': 2, '丁': 1},
    '亥': {'壬': 7, '甲': 3}
}

SPECIAL_STARS_MAP = {
    'stem_based': {
        'Thiên Ất': {'甲': 'Mùi Sửu', '乙': 'Thân Tý', '丙': 'Dậu Hợi', '丁': 'Dậu Hợi', '戊': 'Mùi Sửu', '己': 'Thân Tý', '庚': 'Mùi Sửu', '辛': 'Dần Ngọ', '壬': 'Mão Tỵ', '癸': 'Mão Tỵ'},
        'Văn Xương': {'甲': 'Tỵ', '乙': 'Ngọ', '丙': 'Thân', '丁': 'Dậu', '戊': 'Thân', '己': 'Dậu', '庚': 'Hợi', '辛': 'Tý', '壬': 'Dần', '癸': 'Sửu'},
        'Lộc Thần': {'甲': 'Dần', '乙': 'Mão', '丙': 'Tỵ', '丁': 'Ngọ', '戊': 'Tỵ', '己': 'Ngọ', '庚': 'Thân', '辛': 'Dậu', '壬': 'Hợi', '癸': 'Tý'}
    },
    'branch_based': {
        'Đào Hoa': {'子': 'Dậu', '丑': 'Ngọ', '寅': 'Mão', '卯': 'Tý', '辰': 'Dậu', '巳': 'Ngọ', '午': 'Mão', '未': 'Tý', '申': 'Dậu', '酉': 'Ngọ', '戌': 'Mão', '亥': 'Tý'},
        'Dịch Mã': {'子': 'Dần', '丑': 'Hợi', '寅': 'Thân', '卯': 'Tỵ', '辰': 'Dần', '巳': 'Hợi', '午': 'Thân', '未': 'Tỵ', '申': 'Dần', '酉': 'Hợi', '戌': 'Thân', '亥': 'Tỵ'}
    }
}

class FourPillarsCalculator:
    @staticmethod
    def _get_ten_god(day_stem, target_stem):
        day_el = FIVE_ELEMENTS_MAP.get(day_stem)
        target_el = FIVE_ELEMENTS_MAP.get(target_stem)
        if not day_el or not target_el: return "N/A"
        
        day_pol = YIN_YANG_MAP.get(day_stem)
        target_pol = YIN_YANG_MAP.get(target_stem)
        
        rel = TEN_GODS_MAP.get((day_el, target_el))
        if not rel: return "N/A"
        
        return rel[0] if day_pol == target_pol else rel[1]

    @staticmethod
    def _get_special_stars(stems, branches):
        stars = []
        day_stem = stems[2]
        year_branch = branches[0]
        day_branch = branches[2]
        
        # Stem based
        for star_name, mapping in SPECIAL_STARS_MAP['stem_based'].items():
            targets = mapping.get(day_stem, "").split()
            for branch in branches:
                if FourPillarsCalculator.translate_branch(branch) in targets or branch in targets:
                    stars.append(star_name)
                    break
        
        # Branch based (Year or Day)
        for star_name, mapping in SPECIAL_STARS_MAP['branch_based'].items():
            target_year = mapping.get(year_branch)
            target_day = mapping.get(day_branch)
            for branch in branches:
                if branch == target_year or branch == target_day or FourPillarsCalculator.translate_branch(branch) in [target_year, target_day]:
                    stars.append(star_name)
                    break
                    
        return list(set(stars))

    @staticmethod
    def _get_pattern(stems, branches):
        if not stems[2] or not branches[1]:
            return "Bình thường"

        day_stem = stems[2]
        month_branch = branches[1]

        # 1. Special Patterns (Prosperity Star / Yang Blade)
        prosperity_star = {'甲': '寅', '乙': '卯', '丙': '巳', '丁': '午', '戊': '巳', '己': '午', '庚': '申', '辛': '酉', '壬': '亥', '癸': '子'}
        yang_blade = {'甲': '卯', '丙': '午', '戊': '午', '庚': '酉', '壬': '子'}

        if month_branch == prosperity_star.get(day_stem):
            return "Kiến Lộc Cách"
        
        if day_stem in yang_blade and month_branch == yang_blade[day_stem]:
            return "Dương Nhận Cách"

        # 2. Ordinary Patterns
        hidden_stems = HIDDEN_STEMS_MAP.get(month_branch, {})
        if not hidden_stems:
            return "Bình thường"

        # Sort by weight descending
        sorted_hidden_stems = sorted(hidden_stems.items(), key=lambda item: item[1], reverse=True)
        other_stems = [stems[0], stems[1], stems[3]]
        
        # Check protruding
        for hidden_stem, weight in sorted_hidden_stems:
            if hidden_stem in other_stems:
                ten_god = FourPillarsCalculator._get_ten_god(day_stem, hidden_stem)
                if ten_god not in ["Tỷ", "Kiếp"]:
                    return ten_god + " Cách"

        # If none protrude, use the main energy (Bản khí)
        main_hidden_stem = sorted_hidden_stems[0][0]
        ten_god = FourPillarsCalculator._get_ten_god(day_stem, main_hidden_stem)
        
        if ten_god in ["Tỷ", "Kiếp"]:
            return "Kiến Lộc Cách" if ten_god == "Tỷ" else "Dương Nhận Cách"
            
        return ten_god + " Cách"

    @staticmethod
    def calculate(year, month, day, hour=12, minute=0, is_solar=True, gender=1):
        solar = Solar.fromYmdHms(year, month, day, hour, minute, 0) if is_solar else Lunar.fromYmd(year, month, day).getSolar()
        lunar = solar.getLunar()
        four_pillars = lunar.getEightChar()
        
        stems = [four_pillars.getYearGan(), four_pillars.getMonthGan(), four_pillars.getDayGan(), four_pillars.getTimeGan()]
        branches = [four_pillars.getYearZhi(), four_pillars.getMonthZhi(), four_pillars.getDayZhi(), four_pillars.getTimeZhi()]
        
        # Elements
        scores = {"Kim": 0, "Mộc": 0, "Thủy": 0, "Hỏa": 0, "Thổ": 0}
        for stem in stems:
            if stem:
                el = FIVE_ELEMENTS_MAP.get(stem)
                if el: scores[el] += 5
                
        for branch in branches + [branches[1]]: # Month counts double
            if branch:
                hidden = HIDDEN_STEMS_MAP.get(branch, {})
                for hidden_stem, weight in hidden.items():
                    el = FIVE_ELEMENTS_MAP.get(hidden_stem)
                    if el: scores[el] += weight

        # Ten Gods
        ten_gods = [FourPillarsCalculator._get_ten_god(stems[2], stem) for stem in stems]
        if len(ten_gods) > 2:
            ten_gods[2] = "Nhật Chủ"
            
        # Da Yun (Luck Pillars)
        luck = four_pillars.getYun(gender)
        luck_pillars_data = []
        for lp in luck.getDaYun():
            stem_branch = lp.getGanZhi()
            if stem_branch:
                lp_stem = stem_branch[0]
                lp_branch = stem_branch[1]
                luck_pillars_data.append({
                    "start_year": lp.getStartYear(),
                    "start_age": lp.getStartAge(),
                    "stem": FourPillarsCalculator.translate_stem(lp_stem),
                    "branch": FourPillarsCalculator.translate_branch(lp_branch),
                    "ten_god": FourPillarsCalculator._get_ten_god(stems[2], lp_stem)
                })
        
        return {
            "four_pillars": [
                {"pillar": p, "stem": FourPillarsCalculator.translate_stem(s), "branch": FourPillarsCalculator.translate_branch(b), "ten_god": tg, "hidden_sound": HIDDEN_SOUNDS_MAP.get(s+b if s and b else "")}
                for p, s, b, tg in zip(["Năm", "Tháng", "Ngày", "Giờ"], stems, branches, ten_gods)
            ],
            "element_scores": scores,
            "special_stars": FourPillarsCalculator._get_special_stars(stems, branches),
            "chart_pattern": FourPillarsCalculator._get_pattern(stems, branches),
            "luck_pillars": luck_pillars_data
        }

    @staticmethod
    def translate_stem(stem):
        try: return HEAVENLY_STEMS_VN[HEAVENLY_STEMS.index(stem)]
        except: return stem

    @staticmethod
    def translate_branch(branch):
        try: return EARTHLY_BRANCHES_VN[EARTHLY_BRANCHES.index(branch)]
        except: return branch
