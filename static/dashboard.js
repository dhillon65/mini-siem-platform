const ctx = document.getElementById('eventChart');

if(ctx){

new Chart(ctx, {

    type: 'line',

    data: {

        labels: [
            'Mon',
            'Tue',
            'Wed',
            'Thu',
            'Fri',
            'Sat',
            'Sun'
        ],

        datasets: [{
            label: 'Security Events',

            data: [12,19,7,15,20,25,30],

            tension: 0.4,

            fill: true
        }]
    }
});

}


const pie = document.getElementById('alertChart');

if(pie){

new Chart(pie, {

    type:'doughnut',

    data:{

        labels:[
            'Brute Force',
            'Port Scan',
            'Malware'
        ],

        datasets:[{

            data:[12,5,2]

        }]
    }
});

}