import mysql.connector as myqC
from collections.abc import KeysView, ValuesView
from datetime import datetime
from typing import List, Union, Dict
import logging
from DataHandlers import equalizer_dict,setStr

logging.basicConfig(filename='./error/mysqli_db.log', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')


class MySqlHandler():

    def __init__(self, host:str, user:str, password:str, dataBase:str=""):
        try:
            self.dbConn = myqC.connect(host=host, user=user, passwd=password)
            self.cursor = self.dbConn.cursor()
        except myqC.Error as err:
            if err.errno == myqC.errorcode.ER_ACCESS_DENIED_ERROR:
                return 'Error Password!'
            else: return err.errno
        
        self.database = None
        if dataBase!="": self.connect_db(dataBase)

    
    def createTb(self, tableName, columns, Engine:str='InnoDb', tableComment:str=''):
        """
        """
        if self.getTables(tableName): raise ValueError(f'This table [{tableName}] already exist!')
        column = ','.join(columns)

        query = f"CREATE TABLE `{tableName}` ({column}) ENGINE = \'{Engine}'"
        if tableComment != '':
            query += f" COMMENT = '{tableComment}'"
        
        query+= ';'
        self.cursor.execute(query)

    def insert(self, table, columns, values, createTb: bool = False):
        
        try:
            if createTb and not self.getTb(table_name=table): self.createTb(tbName=table, columns=columns, primary_key='id')
            if isinstance(columns, (KeysView, list, tuple, ValuesView)):
                columns = ','.join([f'`{column}`' for column in columns])
            
            if isinstance(values, (KeysView, list, tuple, ValuesView)):
                value = []
                for val in values:
                    if isinstance(val, (KeysView, list, tuple, ValuesView)):
                        value.append(str(tuple(val)))
                    elif isinstance(val, str):
                        value = str(tuple(values))
                        break
                value = ','.join(value)
            elif isinstance(values, str):
                value = values
            else: 
                raise ValueError("Invalid values format")
            query = f"INSERT INTO `{table}` ({columns}) VALUES {setStr(value)};"
            print(query)
            self.execute(query)
        
        except mysql.connector.Error as error:
            logging.error("Failed to insert data into MySQL table:", error)

    def fetch(self, table:str, columns:str='*', query: str|list[str]|dict[str, int,str,float]='', limit:int=0, Offset:int=0, fetchAll:bool=True, assc:str='', desc:str='', useIndex:str|None=None, detailed:bool=True, fetchQuery:bool=False)->list[str, float, int]:
        """
            fetch()
            -------

            Fetches data from the specified table based on the query.

            Parameters:
                - `table` (str): The name of the table to fetch data from.
                - `query` (str|list|dict|optional): The SQL query/Search parameter that is to be executed.
                - `columns` (str): The columns that needs to be fetched.
                - `limit` (int, optioanl): This parameter is to set the number of columns to fetch.
                - `offset` (int, optional): The parameter if speciied will get the columns from the limit number of columns to the number specifed in this parameter. eg: from column 5 to 23. This parameter will only be in effect of the limit parameter is use.
                - `assc` (str, optional): The columns that are to be fetched in ascending order.
                - `desc` (str, optional): The columns that are to be fetched in descending order.
                - `fetchAll` (bool, optional): The columns that needs to be fetched.

            Returns:
                sqlite3.Row or list of sqlite3.Row: The fetched data.

            Usage Example:
                ```
                # assumning cl is the class like.
                columns =  "column1, column2"
                query = "column1 = 'some_value'"
                desc = "column2"
                data = cl.fetch("my_table", columns, query=query, fetchAll=True, desc=desc)
            ```
        """
        
        if self.getTb(table) == False: raise ValueError(f'The table({table}) is not present in the database.')
        
        if isinstance(query, list)and len(query) > 0:
            query:str= ' AND '.join([i for i in query if i!=''])
        elif isinstance(query, dict)and len(query.keys()) > 0:
            query:str= ' AND '.join([f"{k}='{v}'" for k,v in query.items() if v!=None or v!='']) 
        
        query:str= f' WHERE {query}' if query!='' else ''
        order:str = ''
        if desc != '' or assc != '':
            col:list= self.getColumnNames(table)
            ord:list = []
            if assc!='': ord.append(f'{assc} ASC' if ',' not in assc else ','.join(f'{i} ASC' for i in assc.split(',') if i in col))
            if desc!='': ord.append(f'{desc} DESC' if ',' not in assc else ','.join(f'{i} DESC' for i in desc.split(',') if i in col))
            order = ' ORDER BY ' + ', '.join(ord)           
            
        if limit > 0:
            limit:str = f' LIMIT {str(limit)},{str(Offset)}' if Offset != 0 and Offset > limit else f' LIMIT {str(limit)}'
        else: 
            limit:str = ''

        useidx:str = f' INDEXED BY {useIndex}' if useIndex!=None else ''
        sql_query=f"SELECT {columns} FROM {table}{useidx}{query}{order}{limit};"
        if fetchQuery: return sql_query
        ret = self.execute(sql_query)
        try:
            if ret is not None:
                if detailed==False:
                    if fetchAll: return ret.fetchall()
                    else: return ret.fetchone()
                else:
                    data:list = []
                    col = [column[0] for column in ret.description] if ret.description else []
                    if fetchAll:data = [dict(zip(col, row)) for row in ret.fetchall()]
                    elif ret.fetchone() is not None: data=dict(zip(col, ret.fetchone()))
                    logging.info('Fetched Data on quering("%s") successfully', sql_query)
                    return data
            else: return []
        except Exception as e:
            logging.error('FETCH Func Error(%e)', sql_query)
            print(e)
            return []
        
    def getColumnNames(self, tableName:str)->list:
        """
            getColumnNames()
            ---------------
            Get the name iof the columns of the given table name.
            Parametes:
                - tableName str: Name of the table.
            
            Returns (list):
                Retruns the names of the columns of the given table in a list format.
        """
        return self.execute(f"SHOW COLUMNS FROM {tableName}")
        
    def json_insert(self, tableName, data)->None:
        """
            JSON_INSERT()
            -------------

            This method is used to insert data into the table using json format data.
            Parameters:
                - `tableName`(str):This parametere of the method tales the name of the table in which the data is to inserted.
                - `data`(list[dict]|dict): This parameter takes the data either in dict format or a list containing dicts if multiple entries are to add.
        """
        table_columns = self.getColumnNames(tableName)
        columns, queries = [], []
        if isinstance(data, dict):
            columns, queries = data.keys(), list(data.values())
        elif isinstance(data, list) and len(data) > 0:
            data = equalizer_dict(data)
            columns,queries = data[0].keys(), [list(i.values()) for i in data]
        else:
            raise ValueError('The data type passed is invalid. The data parameter takes a dict or a list of dicts.')
        self.insert(tableName, columns,queries)
     
    def getTb(self, table:str=''):
        """
            The method is to get the list of tables form the database. 
        """
        ret = self.execute("SHOW TABLES")
        tbList = [i[0] for i in ret.fetchall()]
        if table!='': return table in tbList
        return tbList 

    def addIndex(self, tableName:str, index_name:str, columns:list):
        """
            This method is to add index to the tables.
        """
        columns = ','.join(columns)
        query = f'`{index_name}` ({columns})'
        self.alterTb(tableName, 'ADD UNIQUE', query)

    def alterTb(self, tableName:str, catg:str, query:str):
        """
            This method is to used to alter tables in the database. 
        """
        self.cursor.execute(f"ALTER TABLE `{tableName}` {catg} {query};")

    def cleanTb(self, tableName:str):
        """
            This method is to clean the table i.e. it will delete all the data from the table.
        """
        if self.getTables(tableName):
            self.cursor.execute(f'TRUNCATE TABLE `{tableName}`;')
        
    def delTb(self, tableName:str):
        """This method is to delete the specified table."""
        if self.getTables(tableName):
            self.cursor.execute(f'DROP TABLE `{tableName}`;')
        
    def connect_db(self, dataBase:str, create_db:bool=True):
        """
            The task of this mathod is to create new databases in the server.
        """
        if self.getDbList(dataBase)==False and create_db:
            self.createDb(dataBase)
        self.dbConn.database = dataBase
    
    def createDb(self, dataBase:str):
        """
            This method is to crreate a new dataBase.
        """ 
        try:
            if self.getDbList(dataBase): return True
            return self.execute(f'CREATE DATABASE {dataBase}')
        except Exception as e: return e  
    
    def upload_json(self, filePath:str):
        """"""
        from FileHandler import read, write
        data = read(filePath, decode_json=True)
        # self.connect_db(data['db_name'])
        for tb in data['tables']:
            query:list= []
            query.append(f"CREATE TABLE `{tb['table_name']}` ({tuple(tb['column_names'])}) ENGINE = \'InnoDb\';")
            columns = [i.split(' ')[0] for i in tb['column_names']]
            values = ','.join([str(tuple(i))for i in tb['data']])
            query.append(f'INSERT INTO `{tb['table_name']}` ({columns}) VALUES {values};')
            write(f'{data['db_name'].replace('.', '_')}.sql', query, '\n')

    def getDbList(self, present:str=''):
        """
            This method gets the list of databases present in the server.

        """ 
        self.execute("SHOW DATABASES")
        dbList = [i[0] for i in self.cursor.fetchall()]
        if present != '': return present in dbList
        return dbList

    def execute(self, query:str):
        """This method is to execute the mysql queries."""
        try:
            d = self.cursor.execute(query)
            self.dbConn.commit()
            logging.success(f'Exceution success ({query})')
            return d
        except Exception as e: 
            logging.error(f'Exceution error ({query}) -> {e}')
    
    def delDb(self, dataBase:str):
        """This method is to delete dataBases."""
        if self.getDbList(dataBase):
            self.execute(f'DROP DATABASE {dataBase}')
        else:
            raise ValueError('Database does not exist!')

    def close_connection(self):
        """This method is to close the connection."""
        if (self.dbConn.is_connected()):
            self.cursor.purge()
            self.cursor.close()
            self.dbConn.close()