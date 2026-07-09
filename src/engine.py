import pandas as pd



class SalesDataEngine:
    def __init__(self, file_path:str):
        # 将文件读入并赋值给属性df
        self.df = pd.read_csv(file_path, header=0, sep=',')
        self.cleaned_df = None

    def data_engine(self) -> dict:
        # 调度器
        return {
            "cleaned_data": self.data_processing(),
            "regional_revenue": self.get_regional_revenue(),
            "top_product": self.get_top_product_by_region()
        }
        
        
    def data_processing(self) -> pd.DataFrame:
        # 如果有多个方法需要调用data_processing，那么数据就需要清洗多次，保证数据只清洗一次
        if self.cleaned_df is not None:
            return self.cleaned_df
        
        # 保证原数据的安全性
        cleaned_data = self.df.copy()
        
        # 下单数量非正数不符合常理，因此清除
        cleaned_data = cleaned_data[cleaned_data['quantity']>0]
        
        # 订单号为空、订单号重复、状态为未完成的订单都属于无效订单，因此清除
        cleaned_data['order_status'] = cleaned_data['order_status'].str.title()
        cleaned_data = cleaned_data[cleaned_data['order_status'] == 'Completed'].dropna(subset = 'transaction_id').drop_duplicates(subset = 'transaction_id')
        
        # 日期、地区格式不一致会导致筛选时出问题，因此其统一格式
        cleaned_data['order_date'] = cleaned_data['order_date'].str.replace(r'\D', '-', regex = True)
        cleaned_data['order_date'] = pd.to_datetime(cleaned_data['order_date'], errors='coerce')
        cleaned_data['order_date'] = cleaned_data['order_date'].dt.date
        cleaned_data['region'] = cleaned_data['region'].str.title()
        
        # 正常订单但却有金额数值为空、金额格式混乱，因此修改格式并删除空值记录
        cleaned_data['unit_price'] = cleaned_data['unit_price'].str.replace(r'[^0-9.]*', '', regex=True).astype('float64')
        cleaned_data = cleaned_data.dropna(subset = 'unit_price').rename(columns = {'unit_price':'price'})
        self.cleaned_df = cleaned_data
        return self.cleaned_df
    
    def get_regional_revenue(self) -> pd.DataFrame:
        # 根据地区计算营收
        cleaned_df = self.data_processing()
        cleaned_df['revenue'] = cleaned_df['price'] * cleaned_df['quantity'] 
        revenue_df = cleaned_df.groupby(['region','order_date'])['revenue'].sum().reset_index().rename(columns={'revenue':'regional_revenue'})
        return revenue_df
    
    def get_top_product_by_region(self) -> pd.DataFrame:
        # 根据营收计算地区Top1
        cleaned_df = self.data_processing()
        cleaned_df['revenue'] = cleaned_df['price'] * cleaned_df['quantity']
        cleaned_df['revenue_rank'] = cleaned_df.groupby(['region'])['revenue'].rank(method='dense', ascending=False)
        rank_df = cleaned_df[cleaned_df['revenue_rank']==1][['product_name','revenue']]
        return rank_df
    
    def data_engine(self) -> dict:
        # 调度器
        return {
            "cleaned_data": self.data_processing(),
            "regional_revenue": self.get_regional_revenue(),
            "top_product": self.get_top_product_by_region()
        }
