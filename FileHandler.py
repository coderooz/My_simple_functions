import json, csv, os
from openpyxl import Workbook, load_workbook
from PyPDF2 import PdfReader
from DataHandlers import remove_empty_strings, dlist_dict, list_dlist, decode_json, dict_lister



def getFiles(file_path:str='', catg:int=0, extention=None, full_path:bool=False):
    """

    Args:
        file_path (str): Takes the path of the folder that needs to be looked into.
        catg (int): This parameter takes either 1 or 2, where 1 means to only look for files whereas 2 means to lik for directories. Default is 0. Which means both.
            
        
    Returns:
        (dict|list): Returns a list of files or directories in the given file.
    """
    if file_path=='':
        file_path = os.path.dirname(os.path.abspath(__file__))

    files = os.listdir(file_path)

    if full_path or catg==1 or extention!=None:
        files = [f'{file_path}/{file}' for file in files]
                    
    if catg == 1 or extention != None:
        if extention!=None:
            files = [i for i in files if (getExtention(i)) in extention]
        else: 
            files = [i for i in files if os.path.isfile(i)]

    elif catg == 2:
        files = [i for i in files if os.path.isdir(i)]
    elif catg == 0:
        pass
    else: raise ValueError('The parameter passed in catg is invalid. It only accepts 1 or 2 as valid parameter.')
    return files if full_path else [get_only_filename(i) for i in files]

def get_only_filename(full_path):
    """_summary_

    Args:
        full_path (str): _description_

    Returns:
        str: _description_
    """
    return os.path.basename(full_path)

def getFileCatg(file_path:str):
    """
    
    """        
    if os.path.isdir(file_path):
        return 2
    elif os.path.isfile(file_path):
        return 1
    return None

def splitFileName(file_path:str)->str:
    """
        splitFileName()
        ---------------
        Returns the name of the file from the filePath given.

        Args:
            file_path (str): The locaion of the file relative to the program or the full path of the file.

        Returns:
            str: Name of the file.
    """
    return os.path.splitext(get_only_filename(file_path))[0]

def getFileSize(file_path:str):
    """
        getFileSize()
        -------------
        Gets the size of the file in bytes.

    Args:
        file_path (str): _description_

    Returns:
        bytes: _description_
    """

    if os.path.isfile(file_path):
        return os.path.getsize(file_path)
    return False

def getExtention(file:str):
    """_summary_

    Args:
        file (str): _description_

    Returns:
        _type_: _description_
    """
    return os.path.splitext(file)[1].replace('.','')

def get_file_info(self, file:str)->dict:
    """
        get_file_info()
        ---------------
        Gets athe file information if it exists.

        Parameters:
        - `file` str: Takes the file name/path.

        Returns:
        - dict: Returns the information of the file in the dict format. 
            - file_name: Name of the file.
            - ext: Extention of the file.
            - size: Size/ Memory occupied by the file in bytes.
            - full_path: The full path of the file.
    """
    if fileExists(file)==False: raise FileNotFoundError(f"This file({file}) does not exists")
    data:dict = {
        "file_name":get_only_filename(file),
        "ext": getExtention(file),
        "size": getFileSize(file),
        "full_path": os.path.dirname(file)
    }
    return data

def fileExists(file:str)->bool:
    """Checks if a file exists or not"""
    return True if os.path.exists(file) and os.path.isfile(file) else False

def delFiles(filePath:str)->None:
    if fileExists(filePath): os.remove(filePath) 

def write(file_name: str, data, separator='', mode:str='a', write_bytes:bool=False, emptyPervious:bool=False) -> None:
    """
    Appends data to a file.

    :param file_name: The name of the file.
    :param data: The data to be written to the file.
    :param separator: Optional separator to append after the data.
    :param mode: Changes the mode to writing any specific format.
    :param write_bytes: Changes the mode to write to bytes.
    :param emptyPrevious: Cleans the previously inserted data in the file and writes a fresh.
    """
    
    if emptyPervious: 
        mode:str= 'w'
    if write_bytes: 
        mode='wb' if emptyPervious else 'ab'

    if isinstance(data,(list, tuple, set)):
        for d in data: write(file_name, d, separator)
    else:
        with open(file_name, mode, encoding='utf-8', errors='ignore') as file:
            data_type = type(data)
            if data_type == str: file.write(data)
            elif data_type == dict: json.dump(data, file)
            else: TypeError('The data type provided is not supported.')
            file.write(separator)

def read(file_name: str, splitter=None, encode='utf-8', error='ignore', mode:str='r', read_bytes:bool=False, decode_json=False)->str | list | dict | bytes | int | float:
    """
        Reads data from a file.

        :param file_name: The name of the file.
        :param splitter: Optional splitter to split the data.
        :param encode: Encoding of the file.
        :param error: How to handle encoding errors.
        :param decode_json: Whether to decode JSON-formatted data.

        :return: The read data.
    """
    if read_bytes:
        mode, encode, error  = 'rb',None, None
        
    with open(file_name, mode, encoding=encode, errors=error) as file:
        data = file.read()
        if splitter is not None: return [(json.loads(ret) if decode_json else ret) for ret in remove_empty_strings(data.split(splitter))]
        else: return json.loads(data) if decode_json else data    

def write_csv(file_name: str, data, header=None):
    """
    Writes data to a CSV file.

    :param file_name: The name of the CSV file.
    :param data: The data to be written to the CSV file.
    :param header: Optional header for the CSV file.
    """
    with open(file_name, 'w', newline='', encoding='utf-8', errors='ignore') as csvfile:
        csv_writer = csv.writer(csvfile)
        if header:
            csv_writer.writerow(header)
        csv_writer.writerows(data)

def read_csv(file_name: str, header:bool=False):
    """
        read_csv()
        ----------
        Reads data from a CSV file.
        
        Parameter:
        - file_name (str): The name of the CSV file.
        - header (bool, optional): 

        :return: The read data.
    """
    with open(file_name, 'r', encoding='utf-8', errors='ignore') as csvfile:
        csv_reader = csv.reader(csvfile)
        data = [row for row in csv_reader]
        if header == True:
            return dlist_dict(list_dlist(data[1:], data[0]))
        return data
    
# def write_excel(filename, data, mode:str='write', sheetname='Sheet 1', column:int=1, row:int=1):
    # if mode not in ['append', 'write']: 
        # raise ValueError("Mode should be either 'append' or 'write'")
    
    # if mode == 'wr' or not os.path.exists(filename):
    #     workbook = Workbook()
    #     worksheet = workbook.active
    #     worksheet.title = sheetname
    # else:
    #     workbook = load_workbook(filename)
    #     worksheet = workbook.active
        
    # if isinstance(data, dict):
    #     for k,v in data.items():
    #         write_excel(filename, data=v, mode='append', sheetname=k)
    # else:
    #     if isinstance(data, list) and isinstance(data[0], dict):
    #         data_reform = dict_lister(data)
    #         row:int = 1
    #         col:int = 1
    #         for i, he in enumerate(list(data_reform.keys())):
    #             worksheet.cell(row=row, column=i+1, value=he)
    #             row+=1
    #         for _,v in data_reform.items():
    #             for i,val in enumerate(v):
    #                 worksheet.cell(row=i+row, column=col, value=val)
    #             col+=1
    #     elif isinstance(data, list) and isinstance(data[0], list):
    #         for i, row in enumerate(data):
    #             for j, value in enumerate(row): 
    #                 worksheet.cell(row=i+1, column=j+1, value=value)
        
    # workbook.save(filename)

def read_excel(file_name: str, sheet_name=None, organize:bool=False):
    """
    Reads data from an Excel (XLSX) file.

    :param file_name: The name of the Excel file.
    :param sheet_name: Optional sheet name for the Excel file.

    :return: The read data.
    """
    workbook = load_workbook(file_name)
    sheet_data = {}
    if sheet_name!=None and sheet_name in workbook.sheetnames:
        sheet = workbook[sheet_name]
        sheet_data = [list(row) for row in sheet.iter_rows(values_only=True)]
        if organize:
            sheet_data = dlist_dict(list_dlist(sheet_data[1:], sheet_data[0]))
    else:    
        for sheet_name in workbook.sheetnames:
            sheet = workbook[sheet_name]
            data = [list(row) for row in sheet.iter_rows(values_only=True)]
            sheet_data[sheet_name] = dlist_dict(list_dlist(data[1:], data[0])) if organize else data

    return sheet_data

def read_pdf(file_name: str):
    """
    Reads text data from a PDF file.

    :param file_name: The name of the PDF file.

    :return: The read text data.
    """
    with open(file_name, 'rb') as pdf_file:
        pdf_reader = PdfReader(pdf_file)
        text = ''
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text

def read_har(fileName:str):
    entries = []
    urls = []
    data = decode_json(read(fileName).replace('\n','').replace('\r', '').replace('\t', ''))['log']
    for i in data['entries'][1:]:
        full_url = i['request']['url']
        if full_url not in urls and i['request']['headers'][0]['value']=='www.nseindia.com' and '/api' in full_url and full_url != "https://www.nseindia.com/api/marketStatus":
            headers = {hr['name']:hr['value'] for hr in i['request']['headers']}
            entries.append({'file':fileName,'full_url':full_url, 'headers':headers, 'response': i['response']['content']})
            urls.append(full_url)
    return urls, entries
        

