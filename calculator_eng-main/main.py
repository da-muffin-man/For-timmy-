
eco_tips = [
    "Turn off lights when you leave a room.",
    "Use LED light bulbs instead of traditional bulbs.",
    "Unplug chargers when they are not being used.",
    "Switch off electronics instead of leaving them on standby.",
    "Use natural sunlight instead of turning on lights during the day.",
    "Wash clothes at lower temperatures.",
    "Only use the washing machine when you have a full load.",
    "Hang clothes outside to dry instead of using a tumble dryer.",
    "Collect rainwater to water your plants.",
    "Fix dripping taps to avoid wasting water.",
    "Take shorter showers.",
    "Turn off the tap while brushing your teeth.",
    "Install a water-saving showerhead.",
    "Only boil the amount of water you actually need.",
    "Keep doors and windows closed when heating is on.",
    "Improve your home's insulation.",
    "Use thick curtains to keep heat inside during winter.",
    "Seal gaps around doors and windows to prevent draughts.",
    "Lower your thermostat slightly during winter.",
    "Wear warmer clothes instead of turning up the heating.",
    "Use a smart thermostat to manage heating efficiently.",
    "Avoid overheating rooms that nobody is using.",
    "Use solar panels to generate renewable electricity.",
    "Consider a solar water heating system.",
    "Choose an electricity supplier that offers renewable energy.",
    "Use energy-efficient appliances.",
    "Look for appliances with good energy efficiency ratings.",
    "Clean refrigerator coils to help them work efficiently.",
    "Avoid leaving the fridge door open for too long.",
    "Defrost your freezer when necessary.",
    "Cook with lids on pots to reduce energy use.",
    "Use a microwave for small meals instead of a large oven.",
    "Only run the dishwasher when it is full.",
    "Use eco mode on your dishwasher and washing machine.",
    "Avoid wasting food by planning meals.",
    "Freeze leftovers instead of throwing them away.",
    "Grow your own vegetables and herbs.",
    "Plant flowers that attract bees and butterflies.",
    "Plant trees and shrubs in your garden.",
    "Avoid using harmful pesticides in your garden.",
    "Create a small wildlife-friendly area in your garden.",
    "Choose native plants that are suited to your local climate.",
    "Water plants early in the morning to reduce evaporation.",
    "Leave some fallen leaves in garden areas for wildlife.",
    "Avoid cutting the grass too frequently.",
    "Use a watering can instead of a hose when possible.",
    "Repair broken items instead of immediately replacing them.",
    "Buy second-hand furniture.",
    "Donate clothes you no longer need.",
    "Buy durable products that last longer.",
    "Avoid single-use plastic products.",
    "Use rechargeable batteries.",
    "Choose products made from recycled materials.",
    "Buy locally produced food when practical.",
    "Choose seasonal fruit and vegetables.",
    "Reduce the amount of meat you eat if suitable for your household.",
    "Use a reusable coffee cup.",
    "Avoid wasting paper by using digital documents when practical.",
    "Print on both sides of paper.",
    "Reuse scrap paper for notes and drawings.",
    "Use eco-friendly cleaning products.",
    "Make sure cleaning products are disposed of properly.",
    "Avoid flushing wet wipes down the toilet.",
    "Use a reusable mop instead of disposable cleaning pads.",
    "Recycle old electronics at an appropriate recycling centre.",
    "Dispose of batteries at designated collection points.",
    "Avoid pouring cooking oil down the sink.",
    "Use refillable soap dispensers.",
    "Choose biodegradable garden waste bags where appropriate.",
    "Keep your fridge temperature at the recommended setting.",
    "Use draught excluders under doors.",
    "Clean air filters on heating and cooling systems.",
    "Use fans instead of air conditioning when practical.",
    "Close blinds during very hot weather to keep rooms cool.",
    "Open windows when the outdoor air is cooler.",
    "Avoid buying bottled water if safe tap water is available.",
    "Use a reusable lunchbox instead of disposable packaging.",
    "Share rarely used tools with neighbours.",
    "Borrow books instead of always buying new ones.",
    "Choose environmentally friendly paint when decorating.",
    "Use recycled or reclaimed materials for DIY projects.",
    "Install motion-sensor lights in suitable areas.",
    "Use outdoor solar-powered garden lights.",
    "Avoid leaving outdoor lights on unnecessarily.",
    "Collect food scraps for composting.",
    "Use a clothes airer indoors instead of a tumble dryer.",
    "Check for water leaks around your home regularly.",
    "Teach everyone in your household about recycling.",
    "Create a recycling station to make sorting rubbish easier.",
]
# Import
from flask import Flask, render_template, request


app = Flask(__name__)

def result_calculate(size, lights, device):
    # Variables that allow for the calculation of the appliances' energy draw
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5   
    return size * home_coef + lights * light_coef + device * devices_coef 

# The first page
@app.route('/')
def index():
    return render_template('index.html')
# The second page
@app.route('/<size>')
def lights(size):
    return render_template(
                            'lights.html', 
                            size=size
                           )

# The third page
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
                            'electronics.html',                           
                            size = size, 
                            lights = lights                           
                           )

# Calculation
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    return render_template('end.html', 
                            result=result_calculate(int(size),
                                                    int(lights), 
                                                    int(device)
                                                    )
                        )
# The form
@app.route('/form')
def form():
    return render_template('form.html')

#The form's results
@app.route('/submit', methods=['POST'])
def submit_form():
    # Declare variables for the data collection
    name = request.form['name']

    # You can save your data or email it
    return render_template('form_result.html', 
                           # Place the variables here
                           name=name,
                           )

@app.route("/eco")
def eco():
    tip = random.choice(eco_tips)
    return render_template("eco.html", tip=tip)
app.run(debug=True)


