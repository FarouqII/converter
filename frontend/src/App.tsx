import { useState } from "react";

import Sidebar from "./layout/Sidebar";
import Workspace from "./layout/Workspace";

import "./styles/global.css";

function App() {
    const [currentPage, setCurrentPage] = useState("Convert");

    return (
        <div id="content">
            <Sidebar
                currentPage={currentPage}
                setCurrentPage={setCurrentPage}
            />

            <div className="workspace-container">
                <Workspace page={currentPage} />
            </div>
        </div>
    );

}

export default App;