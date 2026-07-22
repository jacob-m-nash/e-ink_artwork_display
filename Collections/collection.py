from abc import ABC, abstractmethod
class Collection(ABC):

    @abstractmethod
    def load_collection(self):
        pass

    @abstractmethod
    def pre_filter_collection(self,filters):
        pass
     
    @abstractmethod
    def get_image(self,image_url):
        pass