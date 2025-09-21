import xml.etree.ElementTree as ET
from typing import List, Dict, Optional
import json
from config import XML_FILE_PATH, DEMO_LIMIT

class PartsParser:
    def __init__(self, xml_file_path: str = XML_FILE_PATH):
        self.xml_file_path = xml_file_path
        self.parts_data = []
        
    def parse_xml(self, limit: Optional[int] = None) -> List[Dict]:
        """Парсит XML файл и возвращает список запчастей"""
        try:
            tree = ET.parse(self.xml_file_path)
            root = tree.getroot()
            
            parts = []
            data_list = root.find('data_list')
            
            if data_list is not None:
                for i, data in enumerate(data_list.findall('data')):
                    if limit and i >= limit:
                        break
                        
                    part = self._extract_part_data(data)
                    if part:
                        parts.append(part)
            
            self.parts_data = parts
            return parts
            
        except Exception as e:
            print(f"Ошибка при парсинге XML: {e}")
            return []
    
    def _extract_part_data(self, data_element) -> Optional[Dict]:
        """Извлекает данные о запчасти из XML элемента"""
        try:
            part = {}
            
            # Основные поля
            part['name'] = self._get_text(data_element, 'partsname', '')
            part['price'] = self._get_text(data_element, 'price', '0')
            part['currency'] = self._get_text(data_element, 'currency', 'руб.')
            part['firm'] = self._get_text(data_element, 'firm', '')
            part['model'] = self._get_text(data_element, 'model', '')
            part['kuzov'] = self._get_text(data_element, 'kuzov', '')
            part['engine'] = self._get_text(data_element, 'engine', '')
            part['oem_code'] = self._get_text(data_element, 'oem_code', '')
            part['producer'] = self._get_text(data_element, 'producer', '')
            part['stock'] = self._get_text(data_element, 'stock', '0')
            part['presence'] = self._get_text(data_element, 's_presence', '')
            part['group'] = self._get_text(data_element, 'group', '')
            part['info'] = self._get_text(data_element, 'info', '')
            part['car'] = self._get_text(data_element, 'car', '')
            part['year'] = self._get_text(data_element, 'year', '0')
            
            # Фотографии
            photos = []
            photos_list = data_element.find('photos_list')
            if photos_list is not None:
                for photo in photos_list.findall('photo_name'):
                    photo_url = photo.text
                    if photo_url:
                        photos.append(photo_url)
            part['photos'] = photos
            
            # Дополнительные поля
            part['origcode'] = self._get_text(data_element, 'origcode', '')
            part['guid'] = self._get_text(data_element, 'guid', '')
            part['used'] = self._get_text(data_element, 'used', '0')
            part['discount'] = self._get_text(data_element, 'discount', '0')
            
            return part
            
        except Exception as e:
            print(f"Ошибка при извлечении данных запчасти: {e}")
            return None
    
    def _get_text(self, element, tag_name: str, default: str = '') -> str:
        """Безопасно извлекает текст из XML элемента"""
        try:
            sub_element = element.find(tag_name)
            if sub_element is not None and sub_element.text:
                return sub_element.text.strip()
            return default
        except:
            return default
    
    def get_demo_data(self) -> List[Dict]:
        """Возвращает ограниченный набор данных для демо"""
        return self.parse_xml(limit=DEMO_LIMIT)
    
    def search_parts(self, query: str, limit: int = 10) -> List[Dict]:
        """Поиск запчастей по запросу"""
        if not self.parts_data:
            self.parse_xml()
        
        query_lower = query.lower()
        results = []
        
        for part in self.parts_data:
            # Поиск по различным полям
            search_fields = [
                part.get('name', ''),
                part.get('firm', ''),
                part.get('model', ''),
                part.get('car', ''),
                part.get('oem_code', ''),
                part.get('producer', ''),
                part.get('group', '')
            ]
            
            if any(query_lower in field.lower() for field in search_fields if field):
                results.append(part)
                if len(results) >= limit:
                    break
        
        return results
    
    def get_parts_by_brand(self, brand: str, limit: int = 10) -> List[Dict]:
        """Получить запчасти по марке автомобиля"""
        if not self.parts_data:
            self.parse_xml()
        
        brand_lower = brand.lower()
        results = []
        
        for part in self.parts_data:
            if (brand_lower in part.get('firm', '').lower() or 
                brand_lower in part.get('car', '').lower()):
                results.append(part)
                if len(results) >= limit:
                    break
        
        return results
    
    def get_parts_by_group(self, group: str, limit: int = 10) -> List[Dict]:
        """Получить запчасти по группе"""
        if not self.parts_data:
            self.parse_xml()
        
        group_lower = group.lower()
        results = []
        
        for part in self.parts_data:
            if group_lower in part.get('group', '').lower():
                results.append(part)
                if len(results) >= limit:
                    break
        
        return results
    
    def get_available_brands(self) -> List[str]:
        """Получить список доступных марок автомобилей"""
        if not self.parts_data:
            self.parse_xml()
        
        brands = set()
        for part in self.parts_data:
            firm = part.get('firm', '').strip()
            if firm:
                brands.add(firm)
        
        return sorted(list(brands))
    
    def get_available_groups(self) -> List[str]:
        """Получить список доступных групп запчастей"""
        if not self.parts_data:
            self.parse_xml()
        
        groups = set()
        for part in self.parts_data:
            group = part.get('group', '').strip()
            if group:
                groups.add(group)
        
        return sorted(list(groups))

# Создаем глобальный экземпляр парсера
parser = PartsParser()

