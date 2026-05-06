import Navbar from "../components/Navbar";
import UploadBox from "../components/UploadBox";

const Home = () =>{
    return (
        <div className="min-h-screen bg-black text-white">

            <Navbar/>

            <div className="text-center mb-16">

            <h1 className="text-7xl font-bold mb-6">
                AI Health Assistant 🩺
            </h1>

            <p className="text-gray-400 text-xl max-w-3xl mx-auto">
                Upload medical reports and get AI-powered health insights,
                OCR extraction, and intelligent analysis instantly.
            </p>

            </div>

            <div className="flex justify-center">
            <UploadBox />
            </div>

        </div>
    )
}

export default Home;