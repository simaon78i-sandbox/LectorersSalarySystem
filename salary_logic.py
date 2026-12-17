def get_tot_hours(lecturer):
    return lecturer['end_hour'] - lecturer['start_hour']

def get_regular_hours(lecturer):
    hours = get_tot_hours(lecturer)
    return hours if hours<=5 else 5

def get_overtime_hours(lecturer):
    overtime = get_tot_hours(lecturer) -5
    return overtime if overtime>=0 else 0

def get_salary(lecturer):
    salary_rate = float(lecturer['hourly_rate'])
    return get_regular_hours(lecturer) * salary_rate + 1.25 * salary_rate*get_overtime_hours(lecturer)
    
def get_lecturers_stats(lecturers):
    total_lecturers = 0
    total_hours = 0
    regular_hours = 0
    overtime_hours = 0
    total_salary = 0
    lecturers_ids = []
    lecturers_stats = []
    lecturers = sorted(lecturers,key=lambda p : p ['lecturer_id'], reverse=True)
    for lecturer in lecturers:
        lecturer_stats = {'lecturer_id':lecturer['lecturer_id'],'name':lecturer['name'],
                                                'total_hours':get_tot_hours(lecturer),'regular_hours':get_regular_hours(lecturer),
                                                'overtime_hours':get_overtime_hours(lecturer),'salary':get_salary(lecturer)}
        if lecturer_stats['lecturer_id'] not in lecturers_ids:
            total_lecturers+=1
            lecturers_ids.append(lecturer_stats['lecturer_id'])
            lecturers_stats.append(lecturer_stats)
        else:
            lecturers_stats[-1]['total_hours']+=lecturer_stats['total_hours']
            lecturers_stats[-1]['regular_hours']+=lecturer_stats['regular_hours']
            lecturers_stats[-1]['overtime_hours']+=lecturer_stats['overtime_hours']
            lecturers_stats[-1]['salary']+=lecturer_stats['salary']
        total_hours+= lecturer_stats['total_hours']
        regular_hours+=lecturer_stats['regular_hours']
        overtime_hours+=lecturer_stats['overtime_hours']
        total_salary+=lecturer_stats['salary']
    return {'status':'Success','total_lecturers':total_lecturers,'total_hours':total_hours,
            "regular_hours": regular_hours,"overtime_hours": overtime_hours,"total_salary": total_salary,"lecturers": lecturers_stats}

    
    
    

    