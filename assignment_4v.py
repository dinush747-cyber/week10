def organize_books(reading_log):
    library_dict = {}
    for string in reading_log:
        parts= string.split(",")
        genre = parts[0]  
        title = parts[1] 
        page_count = int(parts[-1])
        if not genre  in library_dict:
            library_dict[genre] = []
        library_dict[genre].append((title, page_count))    
    return library_dict

def print_genre_stats(library_dict): 
    for genre in library_dict:
        total_pages = 0
        for book in library_dict[genre]:
            total_pages += book[1]   
        print(f"{genre}: {total_pages} pages total ") 

reading_log = [
    "Fantasy,The Hobbit,310",
    "SciFi,Dune,412",
    "Fantasy,Harry Potter,223",
    "Mystery,Sherlock Holmes,300",
    "SciFi,Ender's Game,324",
    "Fantasy,The Alchemist,160"
]

ld = organize_books(reading_log)
print_genre_stats(ld)