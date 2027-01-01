from abc import ABC,abstractmethod
class DataParser(ABC):
    def parser(self):
        self._open()
        self._dataparser()
        self._close()
    def _open(self):
        print("Opening File")
    def _close(self):
        print("Closing File\n") 
    @abstractmethod
    def _dataparser(self):
        pass   
class CSVParser(DataParser):
    def _dataparser(self):
        print("PArsing a CSV FIle.")
class JSONParser(DataParser):
    def _dataparser(self):
        print("Parsing a JSON FIle.")
csv=CSVParser()
json=JSONParser()
csv.parser()
json.parser()