class qualQuan1():
    def qualQuan(dataset):
        qual=[]
        quan=[]
        for columnnames in dataset.columns:
            if dataset[columnnames].dtype=="object":
                #print("This is Object")
                qual.append(columnnames)
            else:
                #print("This is not an Object")
                quan.append(columnnames)
        return qual,quan